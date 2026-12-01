INSERT INTO agent_handoff_logs (
    entry_file, created_at, machine_id, member_role, branch_or_worktree,
    ai_tool, ai_usage_scope, task_summary, decision_rationale, evidence_refs,
    assumptions_added, files_changed, verification_status, verification_detail,
    blocking_or_open, next_handoff_note
) VALUES (
    '20261201_2113_M2_independent_reconciliation.sql', '2026-12-01T21:13:09+08:00',
    'Mac-M2', 'M2', 'role/M2', 'OpenAI Codex',
    'Assisted independent CSV aggregation, spreadsheet authoring and checking, and preparation of English P6/P7 drafts backed by calculated evidence.',
    'Reconcile M1 data and prepare the M2 calculation specification, workbook and narrative drafts.',
    'Use M1 fixed transaction-level exports and exact decimal arithmetic to establish an independent reference on macOS.',
    'M1 94081a527e810a0236cf5873dcca6a48bc20de00; TRANSACTIONS_full.csv SHA-256 d8e6becdb9e66578f4493b6d19cc53b3e4619434289207fcc4bddbe50872ca56; 01, 02, 03, 04c, 05, 05b, 07 export comparisons.',
    'P7 monthly spend and USA/INT views are proposed and contingent on M6 accepting this scope.',
    'workspaces/R2_Reconciliation/KPI_Calculation_Spec.md; Reconciliation_Workbook.xlsx; P6_P7_Narratives_Draft.md; recompute_m2.py; this entry.',
    'PARTIAL',
    'Independent raw-CSV P1-P5 and scatter eligibility agree with M1: 49008 transactions, 464 cardholders, 220 categories, 3 qualifying airline refund employees, 387 FY spenders, 10 over limit and 70 scatter categories. Workbook formulas, saved values, five sheet previews and word counts (P6 176, P7 175) checked. No native Power BI Desktop test on this Mac.',
    'Await M3/M4 Power BI outputs and M5/M6 refreshed screenshots and export numbers. M6 must confirm P7 scope before narrative sign-off.',
    'Send the calculation specification and workbook to M3/M4 for visual comparisons. Have M5 check P6 figure values and M6 align P7 to the selected dashboard, then reconfirm both word limits.'
);
