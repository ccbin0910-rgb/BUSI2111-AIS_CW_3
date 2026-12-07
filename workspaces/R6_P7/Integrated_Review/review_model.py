"""Definitions for the native review tables, columns and measures in the coursework report."""
import json
import sys
from pathlib import Path

USD = '#,0.00;(#,0.00);0.00'
COUNT = '#,0'
CASES = 'Review cases'
RULE = 'Review threshold'
LENS = 'Review lens'
TX = 'TRANSACTIONS'
tables = [
    dict(name=CASES, columns=[('Txn ID','String'),('Employee','String'),('Posted','DateTime'),('Merchant','String'),
                              ('Signed USD','Double'),('Category','String'),('Copies','Int64')], expression="""
VAR Facts = SELECTCOLUMNS (
    TRANSACTIONS, "Txn ID", TRANSACTIONS[TRANSACTION NUMBER (T#)], "Employee", TRANSACTIONS[EMPID],
    "Posted", TRANSACTIONS[DATE], "Merchant", TRANSACTIONS[MERCHANT], "Signed USD", TRANSACTIONS[AMOUNT],
    "Category", TRANSACTIONS[CATEGORY] )
VAR Repeats = FILTER (
    GROUPBY ( FILTER ( Facts, [Signed USD] > 0 ), [Employee], [Posted], [Merchant], [Signed USD],
              "Copies", COUNTX ( CURRENTGROUP (), 1 ) ), [Copies] > 1 )
RETURN NATURALLEFTOUTERJOIN ( Facts, Repeats )"""),
    dict(name=RULE, columns=[('Value','Int64')], expression='GENERATESERIES ( 500, 10000, 500 )'),
    dict(name=LENS, columns=[('Lens','String')], expression='DATATABLE ( "Lens", STRING, { { "All signals" }, { "Potential duplicates" }, { "Credits" }, { "Above threshold" } } )')
]
columns = [dict(table=TX,name='Posting batch',type='String',
                expression='FORMAT ( TRANSACTIONS[DATE], "yyyy-MM", "en-US" )')]
measures = []


def measure(name, expression, fmt=None, table=CASES):
    measures.append(dict(name=name, table=table, expression=expression.strip(), format=fmt))


measure('Test threshold USD', "SELECTEDVALUE ( 'Review threshold'[Value], 2500 )", COUNT)
measure('Selected lens', "SELECTEDVALUE ( 'Review lens'[Lens], \"All signals\" )")
measure('Charge count above', """VAR Cut = [Test threshold USD]
RETURN COALESCE ( CALCULATE ( COUNTROWS ( 'Review cases' ), 'Review cases'[Signed USD] > Cut ), 0 )""", COUNT)
measure('Employees above', """VAR Cut = [Test threshold USD]
RETURN COALESCE ( CALCULATE ( DISTINCTCOUNT ( 'Review cases'[Employee] ), 'Review cases'[Signed USD] > Cut ), 0 )""", COUNT)
measure('Charge USD above', """VAR Cut = [Test threshold USD]
RETURN COALESCE ( CALCULATE ( SUM ( 'Review cases'[Signed USD] ), 'Review cases'[Signed USD] > Cut ), 0 )""", USD)
# The row predicate and the aggregate queue use identical rule semantics.
predicate = """SWITCH ( ModeName, "Potential duplicates", Co > 1, "Credits", Amt < 0,
        "Above threshold", Amt > Cut, Co > 1 || Amt < 0 || Amt > Cut )"""
measure('Queue count', f"""VAR Cut = [Test threshold USD]
VAR ModeName = [Selected lens]
RETURN COALESCE ( COUNTROWS ( FILTER ( 'Review cases', VAR Co = 'Review cases'[Copies]
    VAR Amt = 'Review cases'[Signed USD] RETURN {predicate} ) ), 0 )""", COUNT)
one = """VAR ChosenTxn = SELECTEDVALUE ( 'Review cases'[Txn ID] )
VAR OneCase = NOT ISBLANK ( ChosenTxn )
VAR CaseRow = FILTER ( ALL ( 'Review cases' ), 'Review cases'[Txn ID] = ChosenTxn )
VAR Amt = MAXX ( CaseRow, 'Review cases'[Signed USD] )
VAR Co = COALESCE ( MAXX ( CaseRow, 'Review cases'[Copies] ), 0 )
VAR Cut = [Test threshold USD]"""
measure('Case passes lens', one + f"""
VAR ModeName = [Selected lens]
RETURN IF ( OneCase && {predicate}, 1 )""", '0')
measure('Reason to review', one + """
RETURN IF ( OneCase, SWITCH ( TRUE (), Co > 1 && Amt > Cut, "Possible repeat + high charge",
    Co > 1, "Possible repeat", Amt < 0, "Credit to reconcile", Amt > Cut, "Above test threshold",
    "Outside the current rules" ) )""")
measure('Review priority', one + """
RETURN IF ( OneCase, SWITCH ( TRUE (), Co > 1 && Amt > Cut, "1 · Two signals",
    Co > 1 || Amt < 0, "2 · Verify", Amt > Cut, "3 · Sample", "Outside rules" ) )""")
measure('Evidence to request', one + """
RETURN IF ( OneCase, SWITCH ( TRUE (), Co > 1, "Itemised invoices, orders and approvals",
    Amt < 0, "Original receipt and refund advice", "Invoice and purchase approval" ) )""")
measure('Next review action', one + """
RETURN IF ( OneCase, SWITCH ( TRUE (), Co > 1, "Compare order references for each same-day posting.",
    Amt < 0, "Compare the proposed charge with the issuer reference.",
    "Confirm the purchase purpose and authorised approver." ) )""")
measure('Selected case flag', "IF ( COUNTROWS ( ALLSELECTED ( 'Review cases'[Txn ID] ) ) = 1, 1 )", '0')
# A disconnected case selection leaves the full transaction ledger available for record matching.
case_values = """VAR SelectedID = SELECTEDVALUE ( 'Review cases'[Txn ID] )
VAR Amt = SELECTEDVALUE ( 'Review cases'[Signed USD] )
VAR Emp = SELECTEDVALUE ( 'Review cases'[Employee] )
VAR Shop = SELECTEDVALUE ( 'Review cases'[Merchant] )
VAR Dt = SELECTEDVALUE ( 'Review cases'[Posted] )"""
candidates = """FILTER ( ALL ( TRANSACTIONS ),
    TRANSACTIONS[EMPID] = Emp && TRANSACTIONS[MERCHANT] = Shop &&
    TRANSACTIONS[DATE] < Dt && TRANSACTIONS[DATE] >= Dt - 365 &&
    ROUND ( TRANSACTIONS[AMOUNT], 2 ) >= ROUND ( -Amt, 2 ) )"""
best = """TOPN ( 1, Candidates, TRANSACTIONS[AMOUNT], ASC,
    TRANSACTIONS[DATE], DESC, VALUE ( TRANSACTIONS[TRANSACTION NUMBER (T#)] ), ASC )"""
measure('Candidate charges', case_values + f"""
RETURN IF ( NOT ISBLANK ( SelectedID ) && Amt < 0, COALESCE ( COUNTROWS ( {candidates} ), 0 ) )""", COUNT)
for name, expr, fmt in [
        ('Suggested charge ID','CONCATENATEX ( BestRow, TRANSACTIONS[TRANSACTION NUMBER (T#)], "" )',None),
        ('Suggested charge USD','MAXX ( BestRow, TRANSACTIONS[AMOUNT] )',USD),
        ('Days earlier','DATEDIFF ( MAXX ( BestRow, TRANSACTIONS[DATE] ), Dt, DAY )',COUNT),
        ('Uncredited USD','ROUND ( MAXX ( BestRow, TRANSACTIONS[AMOUNT] ) + Amt, 2 )',USD)]:
    measure(name, case_values + f"""
VAR Candidates = {candidates}
VAR BestRow = {best}
RETURN IF ( NOT ISBLANK ( SelectedID ) && Amt < 0 && COUNTROWS ( BestRow ) = 1, {expr} )""", fmt)
measure('Match status', one + """
RETURN IF ( OneCase, SWITCH ( TRUE (), Amt >= 0 && Co > 1, "Compare same-day postings",
    Amt >= 0, "Check invoice and approval", [Candidate charges] = 0, "No covering charge found",
    [Uncredited USD] = 0, "Possible full match", "Possible partial match" ) )""")
measure('Case heading', """VAR ChosenTxn = SELECTEDVALUE ( 'Review cases'[Txn ID] )
RETURN IF ( ISBLANK ( ChosenTxn ), "Choose a transaction", "Transaction " & ChosenTxn )""")
measure('Match label', 'COALESCE ( [Match status], "Select a transaction to see its review route" )')
measure('Matched ID label', 'VAR ChosenTxn = [Suggested charge ID] RETURN IF ( ISBLANK ( ChosenTxn ) || ChosenTxn = "", "—", ChosenTxn )')
measure('Gap label', 'VAR N = [Days earlier] RETURN IF ( ISBLANK ( N ), "—", FORMAT ( N, "0", "en-US" ) & " days" )')
measure('Residual label', 'VAR A = [Uncredited USD] RETURN IF ( ISBLANK ( A ), "—", FORMAT ( A, "$#,##0.00", "en-US" ) )')
measure('Candidate label', 'VAR N = [Candidate charges] RETURN IF ( ISBLANK ( N ), "—", FORMAT ( N, "0", "en-US" ) )')
measure('Related posting', case_values + """
VAR FID = SELECTEDVALUE ( TRANSACTIONS[TRANSACTION NUMBER (T#)] )
VAR FAmt = SELECTEDVALUE ( TRANSACTIONS[AMOUNT] )
VAR FDate = SELECTEDVALUE ( TRANSACTIONS[DATE] )
VAR SameOwner = SELECTEDVALUE ( TRANSACTIONS[EMPID] ) = Emp && SELECTEDVALUE ( TRANSACTIONS[MERCHANT] ) = Shop
VAR Peer = Amt > 0 && SELECTEDVALUE ( 'Review cases'[Copies], 0 ) > 1 &&
    FDate = Dt && FAmt = Amt && FID <> SelectedID
VAR Covering = Amt < 0 && FDate < Dt && FDate >= Dt - 365 && ROUND ( FAmt, 2 ) >= ROUND ( -Amt, 2 )
RETURN IF ( NOT ISBLANK ( SelectedID ) && NOT ISBLANK ( FID ) && SameOwner && ( Peer || Covering ), 1 )""", '0')
measure('Related days earlier', """IF ( [Related posting] = 1,
    DATEDIFF ( SELECTEDVALUE ( TRANSACTIONS[DATE] ), SELECTEDVALUE ( 'Review cases'[Posted] ), DAY ) )""", COUNT)
measure('Source row visible', """IF ( HASONEVALUE ( 'Review cases'[Txn ID] ) &&
    SELECTEDVALUE ( TRANSACTIONS[TRANSACTION NUMBER (T#)] ) = SELECTEDVALUE ( 'Review cases'[Txn ID] ), 1 )""", '0')
measure('Positive charges USD', 'CALCULATE ( SUM ( TRANSACTIONS[AMOUNT] ), KEEPFILTERS ( TRANSACTIONS[AMOUNT] > 0 ) )', USD, TX)
measure('Signed credits USD', 'CALCULATE ( SUM ( TRANSACTIONS[AMOUNT] ), KEEPFILTERS ( TRANSACTIONS[AMOUNT] < 0 ) )', USD, TX)
measure('Credit postings', 'CALCULATE ( COUNTROWS ( TRANSACTIONS ), KEEPFILTERS ( TRANSACTIONS[AMOUNT] < 0 ) )', COUNT, TX)

if __name__ == '__main__':
    Path(sys.argv[1]).write_text(json.dumps(dict(tables=tables, columns=columns, measures=measures), indent=2), encoding='utf-8')
