INSERT INTO agent_handoff_logs (
    entry_file, created_at, machine_id, member_role, branch_or_worktree,
    ai_tool, ai_usage_scope, task_summary, decision_rationale, evidence_refs,
    assumptions_added, files_changed, verification_status, verification_detail,
    blocking_or_open, next_handoff_note
) VALUES (
    '20261203_1120_M8_scoped_intake_and_blockers.sql',
    '2026-12-03T11:20:00+08:00',
    'Windows-M8',
    'M8',
    'role/M8',
    'Antigravity',
    'Switched to role/M8, extracted fixed inputs from M1/M7/M2 commits, verified SHA-256 hashes and 12 Moodle originals, inspected PBIR JSON definitions of v0 and v1_M7_P1_P3, and drafted M8 UAT ledger and cross-member blocker checklist.',
    'Complete M8 scoped static pre-checks for M1 baseline and M7 P1-P3 candidate and document upstream blockers.',
    'M7 has only integrated P1-P3 while P4-P7, M2 reviews for M4-M6, and D4/D5 remain open; therefore full U01-U12 sign-off cannot run yet, while scoped SHA-256 and PBIR checks can be completed honestly without fabricating Desktop GUI tests.',
    'M1 b910c966ace096a7b970737e1e0260100275e9d3 v0 SHA-256 721421d52963c9965e9343a10fd64f5e5cb25d579693ebbbca2409b613c0ec0b; M7 f3789d21a3a515e7fdb78e7f12f1f62951955bb3 v1_M7_P1_P3 SHA-256 55d5bcf8456a2c2ec46ddee2c82768e1a9342d464e4eda76d88fea67d62b5397; M2 f525e815ac090e09356561952ca2df3a45f93547 workbook SHA-256 f14a21cedebfb9cf0f1700f5f404d8b706873e952ebd96f042545e80fd962272; workspaces/R8_UAT/M8_Static_Verification.json; PBIDesktop.exe 2.160.1151.0 detected.',
    'None. Desktop GUI rendering, screenshots, and fresh visual CSV exports remain NOT_RUN until the M8 member opens the staged PBIX copies in Power BI Desktop.',
    'workspaces/R8_UAT/verify_m8_static.py; workspaces/R8_UAT/M8_Static_Verification.json; workspaces/R8_UAT/M8_Baseline_and_P1_P3_Scoped_PreCheck_Receipt.md; workspaces/R8_UAT/M8_UAT_Checklist_U01_U12.md; workspaces/R8_UAT/M8_阻塞催办清单_待各成员完成项.md; handoff_logs/entries/20261203_1120_M8_scoped_intake_and_blockers.sql',
    'PARTIAL',
    'Static PASS on scoped inputs: 12/12 Moodle originals match source_manifest.json; v0, v1_M7_P1_P3, and M2 workbook SHA-256 exact match; PBIR confirms v1_M7_P1_P3 has 8 pages, 0 maps, Problem 1 active, 4 P1 cards (two large cards labelDisplayUnits=1D, avg card width 412.10), P2 Descending by Total Amount Spent, P3 Descending by Total Transactions, no applied filters on P1-P3, and P4-P7 byte-identical to v0. NOT_RUN: Power BI Desktop GUI opening, screenshots, and visual-menu CSV re-exports.',
    'Full U01-U12 blocked: M7 has not integrated P4-P7 or produced GroupNo_dataanalytics.pbix; M2 reviews missing for M4/M5/M6; M5 textbox 12pt overflow and 2 empty filters open; M6 P7 handoffs awaiting M1/M2/M5 receipts; M4 missing HANDOFF_PLAN.md; D4 GroupNo and D5 member mapping unconfirmed.',
    'M8 member: open local_inputs PBIX files in Power BI Desktop to capture v0 and P1-P3 screenshots/exports, forward M8_阻塞催办清单_待各成员完成项.md to teammates, and confirm whether to commit and push role/M8.'
);
