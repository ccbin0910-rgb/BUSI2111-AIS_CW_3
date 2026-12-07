# Validation and analytical methods

Date: 7 December 2026, Asia/Shanghai. Owner: M6. Overall handoff status: **PARTIAL** because independent M2 review, M7 integration and M8 second-machine UAT remain open. The local tests described below passed.

## Exact tested artifact

The released candidate and the copy reopened in Desktop have the same SHA-256:
`2bb50cc77527f174882f82aef16d9760c9e175a397a607beb191896ddb9ede76`.
The file contains 2,300,662 bytes. Its DataModel hash is
`7d378ae53bb76540f20b8b2470f727f56935d08504733380fca84e37b97cd81b`.

Native testing used Windows Power BI Desktop **2.160.1233.0 x64**, with Chinese application chrome, a 1920 × 1032 captured window and 103% report zoom. The ten final screenshots in [the manifest](Evidence/capture_manifest.json) come from that exact candidate. They are crops of the report canvas; no chart content has been retouched.

[M1 frozen transaction export](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/b910c966ace096a7b970737e1e0260100275e9d3/workspaces/R1_Baseline/Baseline_Summary_Exports/TRANSACTIONS_full.csv) is the independent input. File SHA-256:
`d8e6becdb9e66578f4493b6d19cc53b3e4619434289207fcc4bddbe50872ca56`.
The canonical digest across the eleven original fields is
`81cfa0721f6c8098661e1ce9ce6c95ce8dedb5e192c729dddd016ed914c77694`.
The report baseline is M6 v3 at commit `33e8261db317312dad9b726e640865de997249be`, PBIX SHA-256 `1fe620948bdab6f8a41b06842481c7c072cab0c408e099eecb7cc89e15999b51`.

## Completed checks

| Scope | Method and result | Status |
| --- | --- | --- |
| Original facts | Exported all 49,008 native rows; compared all 11 original fields and existing English category mapping to fixed M1 input. 220 categories and $6,876,303.63 net remain intact. | PASS |
| Existing model | Compared 20 existing measures, source partitions, relationships and original column semantics. Only generated lineageTag/modifiedTime fields are excluded when comparing column identity metadata. | PASS |
| Official answers | Compared existing P1–P6 answer visual queries and filters, allowing display-name changes. Retained eight official page IDs. Original P5 $50,000 annual filter remains independent of simulation. | PASS |
| Review projection | Independently checked all 49,008 projected review rows, duplicate-group sizes and all 49,008 handoff reason/request/action results. | PASS |
| Category measures | Checked all 220 categories: counts, signed net spend and average. | PASS |
| Threshold sensitivity | All 20 thresholds from $500 to $10,000 match independent decimal arithmetic for positive postings, distinct employees, charge amount and deduplicated queue size. | PASS |
| Refund suggestions | All 898 credits match independent candidate count, suggested ID, residual and days calculations. | PASS |
| Duplicate detail | Grouping yields 1,241 groups and 3,862 postings. Transaction 279 has eight other peers. Desktop drillthrough for 33874 showed peers 33875 and 33876. | PASS |
| Layout and language | 83 objects across 10 pages; no out-of-page or overlapping object rectangles; English authored copy, nine explicit English table totals, valid navigation destinations, no map visuals. | PASS |
| Help coverage | All 83 objects have authored English help/alternative text; chart controls use visual-header help and buttons use action tooltips. A representative help tooltip was opened in Desktop. | PASS for configuration and representative UI test |
| Narrative length | P6 245 words. P7 Dashboard 1/2: 191 + 186 words. Review queue/Case evidence: 110 + 95. All four P7-related pages total 582 words, counting text-box headings. | PASS |
| Rebuild | Repacked the layout using the compiled model inside the delivered PBIX. Rebuilt file is byte-identical to the delivered candidate. | PASS |
| Native CSV export | Selected 33874, used the Desktop visual's More options → Export data and saved a CSV. Read-back confirms one row and four English fields. | PASS |

Machine-readable outputs: [report checks](Evidence/report_checks.json), [native checks](Evidence/native_checks.json), [independent threshold cases](Evidence/threshold_tests.csv), [independent refund cases](Evidence/refund_tests.csv). Smaller native exports are retained in [Evidence/Native](Evidence/Native/). The bulk facts, review projection and complete handoff exports are reproducible through the read-only export script; their hashes are recorded in native_checks.json.

## Interactive checks and expected values

Interactive tests were performed during development, followed by reopening the exact final candidate for all ten page captures, complete-month/title checks, duplicate drillthrough and the CSV export. Final native-model exports were taken again from the exact candidate; they independently validate the tested calculations after the last presentation changes. Not every control was clicked again after shortening titles.

| Action | Observed result |
| --- | --- |
| P7 date slider moved to 11 July–30 November 2018 | 11,305 postings; net $1,549,787.16; top five $126,774.60; share 8.18%. The fixed April cohort and US geography benchmarks remain unchanged. |
| P7 monthly line: April 2018 | 2,656 postings; net $407,623.65; top five $112,423.34; share 27.58%. Receipt and merchant views follow the selected month. |
| P7 spending drivers: Airlines | April 110 postings and net $97,415.42. June 42 postings, including 40 positive charges and two credits; credits total −$13,067.12, net −$3,540.99. |
| Review threshold $2,500 → $5,000 | Charge count 88 → 15; employees 53 → 15; positive amount $369,834.50 → $117,077.35; all-signal queue 4,848 → 4,775. |
| Four review lenses at $2,500 | All signals 4,848; Potential duplicates 3,862; Credits 898; Above threshold 88. |
| Duplicate 33874 → Case evidence | Original posting and two separate peer IDs displayed. Return button restores queue threshold/lens; row selection may need to be made again. |
| Credit 36198 → Case evidence | Proposed charge 15923, $13,000; 259 days earlier; residual $0; one covering candidate. |
| Selected credit → handoff | Reason is Credit to reconcile; request is Original receipt and refund advice. A cross-filter defect found during testing was corrected; all 49,008 handoff rows were subsequently checked in the final model. |
| Selected duplicate → CSV | [handoff_33874.csv](Evidence/Native/handoff_33874.csv) contains the selected ID, Possible repeat, requested documents and the order-reference check. |

The final visible report uses English authored labels. Native menus, system prompts and regional date formatting remain dependent on the viewer's Power BI/Windows language settings.

## Rule definitions and limits

All spend uses signed pre-tax AMOUNT and bank posting DATE. The review tables are disconnected from the original fact table; row visibility measures link the selected transaction to source evidence. Original source fields are retained. New definitions are in [review_model.py](review_model.py).

**Potential duplicates.** Group positive postings by exact employee, posting date, statement merchant and amount. Count groups with more than one posting, and retain every distinct transaction ID. The rule detects a reason to inspect invoices and order references. It does not prove duplicate payment; different orders can share this key.

**What-if threshold.** Test each positive posting with amount strictly greater than the selected threshold. The range is $500–$10,000 in $500 steps; default $2,500. Employee count is distinct within the triggered postings. The combined queue is a union of transaction IDs, so overlapping signals are not added twice. These are proposed review thresholds, not approved company policies.

**Review order.** Priority 1 means a possible repeat also exceeds the threshold; priority 2 means possible repeat or credit; priority 3 means a high positive charge alone. These ordinal labels organise human review. They are not calibrated risk probabilities, materiality conclusions or allegations.

**Refund suggestions.** For each negative posting, find positive postings for the same employee and exact statement merchant in the preceding 1–365 days with an amount at least as large as the credit. Compare cents. Suggest the smallest covering charge; break ties using the latest earlier date, then the lowest numeric transaction ID. Residual equals proposed charge minus the credit's absolute amount. This residual does not allocate other credits. Same-day charges, smaller split charges, later credits and candidates older than 365 days are outside the automated rule. A charge can be suggested for more than one credit. Check issuer references before linking transactions or treating a refund as complete.

**Handoff.** The report supplies evidence requests and a suggested next action. Export does not assign a colleague, update review status or close a case. Those require a separate process or write-back system.

**P7 interpretation.** The fixed April international cohort is followed across the other 20 months to distinguish a small single-month concentration from persistence. Company decline is separated into gross decreases and offsetting increases. Excluding June airline credits changes the calculated company decline from $146,680.31 to $133,613.19; this is an arithmetic sensitivity check, not proof of operational savings. Geographic posting share and net-spend share support different sample choices.

## Reproduce the checks

Run from the role/M6 worktree root with Python 3. The verification scripts use the standard library and repository files. Git must contain M1's fixed input commit.

```text
python -B -X utf8 workspaces/R6_P7/Integrated_Review/verify_review_data.py
python -B -X utf8 workspaces/R6_P7/Integrated_Review/verify_report.py
python -B -X utf8 scripts/verify_cw3_repo.py --strict-warnings --pbix workspaces/R6_P7/Integrated_Review/GroupNo_dataanalytics_Enhanced_Candidate.pbix
python -B -X utf8 handoff_logs/query_logs.py --check --summary
```

For native verification, open one copy of the candidate in Power BI Desktop. Run [export_native_evidence.ps1](export_native_evidence.ps1) in Windows PowerShell with the absolute PBIX path, a directory containing compatible Microsoft AnalysisServices Core, Tabular.Json, Tabular and AdomdClient DLLs, and a local output folder. The script identifies the Desktop engine belonging to that exact file, exports the ten [DAX queries](Queries/) and model definition, and does not mutate the model. Use your installed tools' compatible DLLs; no DLL is bundled here.

```powershell
& .\workspaces\R6_P7\Integrated_Review\export_native_evidence.ps1 -PbixPath "ABSOLUTE_PATH_TO_OPENED_COPY.pbix" -TomDllDirectory "ABSOLUTE_PATH_TO_COMPATIBLE_DLLS" -OutputDirectory "ABSOLUTE_LOCAL_EXPORT_FOLDER"
python -B -X utf8 workspaces/R6_P7/Integrated_Review/verify_native.py --export-dir "ABSOLUTE_LOCAL_EXPORT_FOLDER" --baseline-model workspaces/R6_P7/Integrated_Review/Evidence/v3_model_reference.json --opened-pbix "ABSOLUTE_PATH_TO_OPENED_COPY.pbix"
```

[build_report.py](build_report.py) rebuilds the report layout from v3 and a compiled model. It does not compile or refresh DAX. To reproduce the delivered layout without modifying the candidate:

```text
python -B -X utf8 workspaces/R6_P7/Integrated_Review/build_report.py --model-pbix workspaces/R6_P7/Integrated_Review/GroupNo_dataanalytics_Enhanced_Candidate.pbix --output "ABSOLUTE_PATH_TO_A_NEW_COPY.pbix"
```

Changing the definitions in review_model.py requires applying and recalculating those definitions in an appropriate Desktop/TOM model before rebuilding. Do not treat a source-code change alone as a changed PBIX.

## Outstanding independent work

M2 review of this version: **NOT_RUN by M2**. M7 adoption into the final submission: **NOT_RUN**. M8 second-machine review of this version: **NOT_RUN**. Cloud publishing, write-back, source refresh against another person's local paths and every possible combination of simultaneous filters were not tested. The delivered cached dataset opens locally without requiring a refresh. Follow [Handoff.md](Handoff.md) for acceptance steps and return files.
