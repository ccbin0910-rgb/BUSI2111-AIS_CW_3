# English report pages and integration receipt

**Current M6 delivery** is [v3_P7.pbix](v3_P7.pbix). The fixed input is the [published M6 v2](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/2fe6bceebfd3474dd916094667b2e01f7072420d/workspaces/R6_P7/v2_P7.pbix). The new file is 1,596,891 bytes. Its SHA-256 is `1fe620948bdab6f8a41b06842481c7c072cab0c408e099eecb7cc89e15999b51`. This receipt, the PBIX and the evidence below travel in the same role/M6 commit.

## What the reader sees

| Page | Change on the report canvas | Desktop evidence |
| --- | --- | --- |
| Problem 7 Dashboard 1 | Country shows the two data values, INT and USA. Both unchecked includes both countries. The tables use **Total**. The US state chart uses **Postings** and **Net spend**, with numeric percentage labels. | [Procurement concentration](Evidence/66_v3_Procurement_EN.png) |
| Problem 7 Dashboard 2 | The waterfall names each step in English. The heading explains which colours represent an increase, a decrease and a month total. Signed labels show full USD to the cent. The ledger and posting breakdown use **Total**. | [Spending drivers](Evidence/67_v3_Spending_EN.png) · [Selected residual group](Evidence/69_v3_Other_Categories_EN.png) |
| Problems 1–6 | The summary cards already had English captions. Five tables on Problems 2–5 now set their total label explicitly. The scatter chart has an authored title and axes labelled **Transactions** and **Average transaction (USD)**. | [Problem 6 scatter plot](Evidence/68_v3_Scatter_EN.png) |

The earlier file left the total label, waterfall legend, remainder group and some number units to the Power BI client. A Chinese-language Desktop supplied Chinese words even though the analysis and model culture were English. The saved DAX query tab is also named *Measure catalog*. Desktop menus, filter-pane commands, calendar controls and built-in hover instructions can still follow the viewer's language. The work did not require changing Windows or Desktop preferences. [Microsoft language support](https://learn.microsoft.com/en-us/power-bi/fundamentals/supported-languages-countries-regions) · [Microsoft report label guidance](https://learn.microsoft.com/en-us/power-bi/guidance/multiple-language-translation)

## Why the waterfall still reconciles

The model groups the five largest absolute category movements in the fixed April–June 2018 comparison under their familiar English names. A sixth group, **Other categories**, holds all remaining source categories. Power BI draws and filters these groups from transaction data. The five names are fixed for this question. If the comparison months change, rerank the categories. The ledger retains all 155 categories with activity in either month. [Calculated column](P7_Bridge_Category.dax) · [Six reconciled groups](Evidence/P7_v3_Bridge.csv)

| Check | Result |
| --- | ---: |
| April net spend / June net spend | $407,623.65 / $260,943.34 |
| Sum of the six signed movements | −$146,680.31 |
| Other categories, covering 150 categories across the two months | −$23,051.36 |
| April / June net spend after selecting Other categories | $244,563.47 / $221,512.11 |
| April / June posting counts for that selection | 2,044 / 1,714 |
| Company-wide change after excluding the two June airline credits | −$133,613.19 |

## Local verification

M6 opened a byte-identical copy in Windows Power BI Desktop 2.160.1233.0 with Chinese application text. The first five page canvases were also reviewed on a test copy with the same first-five page definitions and model. M6 reopened the final file and inspected the corrected scatter plot and both P7 pages. The PNGs are crops of the report canvas. Clicking INT showed 1,217 postings, $249,984.48 net and a 20.61% top-five share. Clearing INT restored 49,008 postings, $6,876,303.63 and 10.39%. Selecting the residual waterfall bar filtered the posting breakdown to the two amounts above. The company cards continued to show company-wide results.

- All 47 visual definitions and all eight pages passed the authored-text check. All 12 tables with totals have an explicit English label. The P7 page IDs, right-hand text, interactions and report startup page match v2. P7 contains 378 textbox words across the two pages.
- An independent query against the reopened delivery exported all 49,008 transactions. The 11 source fields matched M1, and the original short category labels matched on every row. The canonical source-field digest is `81cfa0721f6c8098661e1ce9ce6c95ce8dedb5e192c729dddd016ed914c77694`. The two live model definitions matched after accounting for the added grouping column, the instance name and two timestamps. All 20 existing measure definitions matched. The delivered DataModel SHA-256 is `14e36aa6bd623013685efb6a7636d8161a18c531041857b37c1d7909d1c9cc87`. [Fixed M1 transactions](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/b910c966ace096a7b970737e1e0260100275e9d3/workspaces/R1_Baseline/Baseline_Summary_Exports/TRANSACTIONS_full.csv)
- Better Design reported no spacing findings for the two native pages at report widths of 1,064, 1,280 and 1,316 pixels. Its copy check passed for each chart area and each analysis panel. Flattening a whole page into one stream of text produced one serious density finding per page. Both course-template analysis columns are visible in the screenshots. The plugin's web-component structure rules were inapplicable to native Power BI visuals. Mobile-device rendering and cross-machine acceptance remain open. [Procurement page](Evidence/66_v3_Procurement_EN.png) · [Spending page](Evidence/67_v3_Spending_EN.png)

Run these from the repository root. The first command reads the fixed M1 commit. Add `--desktop-facts <csv>` to compare a fresh export of the 11 raw fields plus the original P7 category label.

```text
python -B -X utf8 workspaces/R6_P7/verify_p7_english.py
python -B -X utf8 workspaces/R6_P7/reconcile_p7_v2.py --check
python -B -X utf8 scripts/verify_cw3_repo.py --strict-warnings --pbix workspaces/R6_P7/v3_P7.pbix
python -B -X utf8 handoff_logs/query_logs.py --check --summary
```

## Handoff through the repository

| Recipient | Input, test and acceptance | Return on the recipient's role branch |
| --- | --- | --- |
| M2 | Using the fixed M1 source above, independently sum the five named categories and the residual. Check the 155-category union and the six changes against the CSV. The outstanding v2 cohort and credit-sensitivity checks are listed in the [earlier receipt](P7_v2_Review_and_Handoff.md#m2). M2's [existing sign-off](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/387f582be4327d77772fe630a5c8daa32fc16de7/workspaces/R2_Reconciliation/M6_P7_Review_Receipt.md) covers v1. | Return source commit, hash and numerical differences in `workspaces/R2_Reconciliation/M6_P7_v3_Review_Receipt.md` and an SQL entry to M6, M7 and M8. |
| M7 | Compare your current candidate with the fixed v2 input and this delivery. If migrating the P7 pages into a newer model, first add the supplied hidden text calculated column to TRANSACTIONS, with summarisation set to None. Use it for the waterfall breakdown. Preserve the twelve explicit total captions, the P6 title and axis labels, the P7 country options and navigation. Check the residual row and the company total after reopening the integration copy. | Return the integrated file commit, hash, model change and screenshots in `workspaces/R7_Integration/M6_P7_v3_Integration_Receipt.md` with SQL for M6 and M8. |
| M8 | On a second Windows computer, open the fixed candidate from M7. Record Desktop version, application language and zoom. Read the chart labels and totals on the two P7 pages, repeat the INT reset and residual selection above, then check the P6 title and the five upstream table totals. Verify both P7 navigation buttons in Desktop. | Return evidence and any remaining localised canvas wording in `workspaces/R8_UAT/M6_P7_v3_UAT_Receipt.md` with SQL for M7 and M6. |
