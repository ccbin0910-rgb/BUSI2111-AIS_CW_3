INSERT INTO agent_handoff_logs (
    entry_file, created_at, machine_id, member_role, branch_or_worktree, ai_tool,
    ai_usage_scope, task_summary, decision_rationale, evidence_refs, assumptions_added,
    files_changed, verification_status, verification_detail, blocking_or_open, next_handoff_note
) VALUES (
    '20261207_1928_M6_p7_english_display.sql', '2026-12-07T19:28:31+08:00', 'Windows-M6', 'M6', 'role/M6', 'OpenAI Codex, Better Design',
    'Codex updated Power BI display definitions, added the native English bridge grouping, checked live data and reviewed the Chinese-language Desktop render. Better Design checked layout and copy.',
    'Release v3 English report pages, with fixed table totals, country choices, waterfall labels to the cent, and P6 chart title and axes.',
    'Native defaults localised visible labels. A calculated grouping retains both endpoint totals, every source category and interactive posting detail while allowing an English residual label.',
    'M6 v2 2fe6bceebfd3474dd916094667b2e01f7072420d. M1 data b910c966ace096a7b970737e1e0260100275e9d3. v3 PBIX SHA-256 1fe620948bdab6f8a41b06842481c7c072cab0c408e099eecb7cc89e15999b51. P7_v3_English_Display_Receipt.md and Evidence/66 to 69.',
    'The five named groups are the five largest absolute changes for the fixed April and June 2018 comparison. Rerank if the period changes.',
    'workspaces/R6_P7/v3_P7.pbix, P7_Bridge_Category.dax, verify_p7_english.py, P7_v3_English_Display_Receipt.md, README.md, M6_Handoff_Plan.md, Evidence/P7_v3_Bridge.csv, Evidence/66_v3_Procurement_EN.png, 67_v3_Spending_EN.png, 68_v3_Scatter_EN.png, 69_v3_Other_Categories_EN.png, handoff_logs/entries/20261207_1928_M6_p7_english_display.sql',
    'PARTIAL',
    'M6 Desktop 2.160.1233.0 zh-CN. Verified 8 pages, 47 definitions and 12 explicit Total labels. All 49,008 rows and 11 original fields matched M1. All 20 previous measures matched. Six groups cover 155 active categories. Selecting Other categories returned April 244563.47 and June 221512.11. English screenshots and Better Design results are in the receipt.',
    'M2 independent review of v2 and v3, M7 integration, and M8 second-machine UAT remain open. Native application menus and system tooltips use the viewer language.',
    'M2, M7 and M8 should use the v3 receipt and PBIX from this commit. Return evidence and SQL on the respective role branches using the named receipt paths.'
);
