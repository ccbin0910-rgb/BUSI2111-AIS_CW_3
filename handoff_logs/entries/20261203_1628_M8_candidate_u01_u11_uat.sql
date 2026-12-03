INSERT INTO agent_handoff_logs (
    entry_file, created_at, machine_id, member_role, branch_or_worktree,
    ai_tool, ai_usage_scope, task_summary, decision_rationale, evidence_refs,
    assumptions_added, files_changed, verification_status, verification_detail,
    blocking_or_open, next_handoff_note
) VALUES (
    '20261203_1628_M8_candidate_u01_u11_uat.sql',
    '2026-12-03T16:28:00+08:00',
    'Windows-M8-Distinct',
    'M8',
    'role/M8',
    'Antigravity',
    'Verified M7 eight-page candidate SHA-256, ran static PBIR/map/filter/word-count scans, automated Power BI Desktop 2.160.1151.0 on a Windows PC distinct from M7 across all 8 pages + Table/Model views, tested P4 EMPID 198 filtering and P7 INT slicer + Dashboard 2 navigation, and reconciled P2/P3/P5 live Desktop grids against M2 Reconciliation_Workbook.xlsx.',
    'Execute cross-machine U01-U11 UAT on M7 eight-page GroupNo_dataanalytics_Candidate.pbix and narrow remaining blockers to M2, M1 spot check, and D4/D5.',
    'M7 ee32e6a delivered the complete 8-page candidate so M8 can execute U01 and U03-U11 on a distinct Windows machine immediately, while keeping U02/U12 NOT_RUN and U04/U10 PARTIAL until M2 P4-P7 review, M1 model spot check, P2 standalone Export Data CSV, and D4/D5 close.',
    'M7 ee32e6a GroupNo_dataanalytics_Candidate.pbix SHA-256 a63a81c4b2da17bb882c3fee14e975390bea5ecbff17705aad35767dc9968eab; M2 f525e81 workbook f14a21cedebfb9cf0f1700f5f404d8b706873e952ebd96f042545e80fd962272; workspaces/R8_UAT/Evidence/Full_UAT_*.png, Full_UAT_P3_Live.csv, Full_UAT_P5_Live.csv, Full_UAT_Static_Verification.json, Full_UAT_Data_Reconciliation.json.',
    'Distinct Windows PC confirmed by M8 member for cross-machine U11. Standalone P2 Export Data menu CSV remains pending final build manual click due to Win32 #32770 UIPI isolation.',
    'workspaces/R8_UAT/verify_m8_full_static.py; workspaces/R8_UAT/reconcile_full_uat.py; workspaces/R8_UAT/M8_Candidate_UAT_Report.md; workspaces/R8_UAT/M8_UAT_Checklist_U01_U12.md; workspaces/R8_UAT/M8_阻塞催办清单_待各成员完成项.md; workspaces/R8_UAT/Evidence/Full_UAT_*; handoff_logs/entries/20261203_1628_M8_candidate_u01_u11_uat.sql',
    'PARTIAL',
    'Candidate PASS on distinct Windows PC (Power BI Desktop 2.160.1151.0): U01 (49,008 rows, TAX 0.00, non-SUM IDs, hidden P7 category label), U03 (49008 / 6,876,303.63 / 140.31 / 464), U05 (348=20/362=6/198=3, selecting 198 filters 33878/33879/9124), U06 (10/10 over-limit rows exact match & descending vs M2, total 757,000.38), U07 (70 categories >=100, 245 words readable on one screen at 12pt in 436px box), U08 (0 page/report USA traps, INT slicer 20.61% / 249,984.48 / EURAIL, nav button to D2 -146,680.31), U09 (0 maps across 8 pages), U11 (all 8 pages opened cleanly). PARTIAL: U04 (P3 220/220 categories 0 mismatches, P2 top 26 + total 0 mismatches, standalone P2 menu CSV pending) and U10 (P6 245 words verified; P7 162+171=333 words <=600 verified, pending M2 P7 audit). NOT_RUN: U02, U12.',
    'Pending M2 P4-P7 review receipt (role/M2 still at 953cfbd), M1 model spot check on ee32e6a, D4 GroupNo & Moodle requirements, D5 member mapping, and final renamed GroupNo_dataanalytics.pbix reopen/upload.',
    'Confirm with M8 member whether to commit and push these candidate U01-U11 results to origin/role/M8; urge M2, M1, and team lead for D4/D5; run final U12 sign-off once GroupNo_dataanalytics.pbix is produced.'
);
