"""Recompute the two P7 decision cases from M1's frozen ledger. Use --check to verify the published CSV."""

import argparse
import csv
import hashlib
import io
import subprocess
import tempfile
from collections import defaultdict
from dataclasses import dataclass
from datetime import date
from decimal import Decimal
from pathlib import Path

from verify_p7 import CSV_PATH, CSV_SHA, HERE, M1, ROOT, Spend, facts_fingerprint, percent


OUTPUT = HERE / "Evidence" / "P7_v2_decision_checks.csv"
APRIL_START = date(2018, 4, 1)
MAY_START = date(2018, 5, 1)
JUNE_START = date(2018, 6, 1)
JULY_START = date(2018, 7, 1)
ZERO = Decimal(0)


@dataclass(frozen=True)
class Posting:
    number: str
    posted: date
    amount: Decimal
    merchant: str
    category: str
    country: str
    employee: str


def read_ledger():
    raw = subprocess.check_output(["git", "-C", str(ROOT), "show", f"{M1}:{CSV_PATH}"])
    if hashlib.sha256(raw).hexdigest() != CSV_SHA:
        raise ValueError("The raw ledger does not match M1's fixed SHA-256")
    # Shares the original P7 checks for eleven fields, unique IDs, posting dates and cent precision.
    facts = facts_fingerprint(raw)
    if facts["rows"] != 49_008 or facts["source_fields"] != 11:
        raise ValueError("Unexpected source dimensions")
    return [
        Posting(row["TRANSACTION NUMBER (T#)"], date.fromisoformat(row["DATE"]),
                Decimal(row["AMOUNT"]), row["MERCHANT"], row["CATEGORY"], row["COUNTRY"], row["EMPID"])
        for row in csv.DictReader(io.StringIO(raw.decode("utf-8-sig")))
    ]


def signed_net(postings):
    return sum((posting.amount for posting in postings), ZERO)


def by_statement_name(postings):
    amounts = defaultdict(Spend)
    for posting in postings:
        amounts[posting.merchant].add(posting.amount)
    return amounts


def metrics(scope, subject, *entries):
    """One value per CSV row. Month or country scope stays visible on every observation."""
    for measure, value, unit in entries:
        cell = format(value, ".2f") if isinstance(value, Decimal) else str(value)
        yield scope, subject, measure, cell, unit


def fixed_cohort(postings):
    international = [p for p in postings if p.country == "INT"]
    april = [p for p in international if APRIL_START <= p.posted < MAY_START]
    other_months = [p for p in international if not APRIL_START <= p.posted < MAY_START]
    april_names = by_statement_name(april)
    # Resolve equal signed cent amounts by the original statement name, exactly as in the P7 ranking.
    leaders = sorted(april_names, key=lambda name: (-april_names[name].net, name))[:5]

    for label, scope_postings in [("INT | 2018-04", april), ("INT | All other posting months", other_months)]:
        by_name = by_statement_name(scope_postings)
        months = {(p.posted.year, p.posted.month) for p in scope_postings}
        scope_net = signed_net(scope_postings)
        cohort_net = sum((by_name[name].net for name in leaders if name in by_name), ZERO)
        yield from metrics(label, "All INT postings",
                           ("Observed posting months", len(months), "months"),
                           ("Postings", len(scope_postings), "postings"),
                           ("Distinct original statement names", len(by_name), "names"),
                           ("Signed net spend", scope_net, "USD"))
        yield from metrics(label, "Same five April statement names",
                           ("Names present", sum(name in by_name for name in leaders), "names"),
                           ("Postings", sum(by_name[n].count for n in leaders if n in by_name), "postings"),
                           ("Signed net spend", cohort_net, "USD"),
                           ("Share of all INT net spend in this period", percent(cohort_net, scope_net), "percent"))
        for rank, name in enumerate(leaders, start=1):
            spend = by_name.get(name, Spend())
            yield from metrics(label, name, ("Fixed April rank", rank, "rank"),
                               ("Postings", spend.count, "postings"), ("Signed net spend", spend.net, "USD"))


def trace_and_movement(postings):
    # Select by unsigned amount across the entire ledger before comparing merchant, employee and sign.
    pair = sorted((p for p in postings if abs(p.amount) == Decimal("13000")),
                  key=lambda p: (p.posted, p.number))
    if len(pair) != 2:
        raise ValueError("Expected two ledger records at exactly USD 13,000 in absolute value")
    first, last = pair
    if (first.merchant, first.employee, first.amount) != (last.merchant, last.employee, -last.amount):
        raise ValueError("The two records do not have the same descriptor, employee and opposite signed amounts")
    ledger_scope = "Both countries | Full posting period"
    yield from metrics(ledger_scope, "Absolute USD 13000",
                       ("Matching postings", len(pair), "postings"),
                       ("Days between the two posting dates", (last.posted - first.posted).days, "days"),
                       ("Confirmation evidence", "Original invoice or ticket reference required", "interpretation"))
    for posting in pair:
        yield from metrics(ledger_scope, f"Transaction {posting.number}",
                           ("Posting date", posting.posted.isoformat(), "ISO date"),
                           ("Signed net spend", posting.amount, "USD"),
                           ("Original statement name", posting.merchant, "source text"),
                           ("Employee ID", posting.employee, "source ID"),
                           ("Merchant category", posting.category, "source text"),
                           ("Country", posting.country, "source text"))

    april = [p for p in postings if APRIL_START <= p.posted < MAY_START]
    june = [p for p in postings if JUNE_START <= p.posted < JULY_START]
    june_air = [p for p in june if p.category == "AIRLINES"]
    charges = [p for p in june_air if p.amount > 0]
    credits = sorted((p for p in june_air if p.amount < 0), key=lambda p: (p.posted, p.number))
    for name, subset in [("AIRLINES positive postings", charges), ("AIRLINES credits", credits),
                         ("All AIRLINES postings", june_air)]:
        yield from metrics("Both countries | 2018-06", name, ("Postings", len(subset), "postings"),
                           ("Signed net spend", signed_net(subset), "USD"))
    for p in credits:
        yield from metrics("Both countries | 2018-06", f"AIRLINES credit {p.number}",
                           ("Original statement name", p.merchant, "source text"),
                           ("Signed net spend", p.amount, "USD"))

    # The counterfactual removes only the June AIRLINES credit transaction IDs. April remains the observed base.
    excluded = {p.number for p in credits}
    retained_june = [p for p in june if p.number not in excluded]
    april_net = signed_net(april)
    april_scope = "Both countries | 2018-04"
    two_month_scope = "Both countries | 2018-06 compared with 2018-04"
    yield from metrics(april_scope, "Observed company total", ("Postings", len(april), "postings"),
                       ("Signed net spend", april_net, "USD"))
    for label, subset in [("As posted", june), ("Without June AIRLINES credits", retained_june)]:
        june_net = signed_net(subset)
        change = june_net - april_net
        yield from metrics(two_month_scope, label, ("June postings retained", len(subset), "postings"),
                           ("June signed net spend", june_net, "USD"), ("June minus April", change, "USD"),
                           ("Amount of decline divided by April net spend", percent(-change, april_net), "percent"))

    changes = defaultdict(Decimal)
    for p in april:
        changes[p.category] -= p.amount
    for p in june:
        changes[p.category] += p.amount
    declines = sorted(((change, name) for name, change in changes.items() if change < 0))
    top_three = -sum((change for change, _ in declines[:3]), ZERO)
    gross_decline = -sum((change for change, _ in declines), ZERO)
    net_decline = april_net - signed_net(june)
    for change, name in declines[:3]:
        yield from metrics(two_month_scope, name, ("June minus April", change, "USD"))
    yield from metrics(two_month_scope, "Three largest category declines",
                       ("Combined decline, absolute value", top_three, "USD"),
                       ("Company net decline, absolute value", net_decline, "USD"),
                       ("All category decreases, absolute sum", gross_decline, "USD"),
                       ("Share of company net decline", percent(top_three, net_decline), "percent"),
                       ("Share of all category decreases", percent(top_three, gross_decline), "percent"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Compare recomputed evidence to the frozen CSV")
    args = parser.parse_args()
    postings = read_ledger()
    table = io.StringIO(newline="")
    writer = csv.writer(table, lineterminator="\n")
    writer.writerow(["analysis", "scope", "subject", "measure", "value", "unit"])
    count = 0
    for page, records in [("P7 D1 | Fixed April merchant cohort", fixed_cohort(postings)),
                          ("P7 D2 | Credits and company movement", trace_and_movement(postings))]:
        for row in records:
            writer.writerow((page, *row))
            count += 1
    evidence = table.getvalue()
    if args.check:
        if OUTPUT.read_text(encoding="utf-8") != evidence:
            raise SystemExit(f"FAIL: {OUTPUT.name} differs from the fixed-ledger recomputation")
        action = "matches"
    else:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", newline="", dir=OUTPUT.parent,
                                         delete=False) as tmp:
            tmp.write(evidence)
        staged = Path(tmp.name)
        try:
            staged.replace(OUTPUT)
        finally:
            staged.unlink(missing_ok=True)
        action = "written"
    print(f"PASS: {OUTPUT.name} {action}, {count} observations from {len(postings):,} fixed M1 postings.")
    print(f"Source commit {M1}; CSV SHA-256 {hashlib.sha256(evidence.encode('utf-8')).hexdigest()} (LF).")


if __name__ == "__main__":
    main()
