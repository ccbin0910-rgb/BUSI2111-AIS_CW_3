INSERT INTO agent_handoff_logs (
    entry_file, created_at, machine_id, member_role, branch_or_worktree,
    ai_tool, ai_usage_scope, task_summary, decision_rationale, evidence_refs,
    assumptions_added, files_changed, verification_status, verification_detail,
    blocking_or_open, next_handoff_note
) VALUES (
    '20261203_1458_M7_full_integration.sql', '2026-12-03T14:58:00+08:00', 'Windows-M7', 'M7', 'role/M7',
    'OpenAI Codex',
    'Assisted with source hash checks, PBIR and native Power BI Desktop integration, Windows interaction testing, fixed workbook and DAX checks, and evidence and receipt preparation.',
    'Integrated P1–P7 into one eight-page Power BI candidate for M8 UAT and M1 model sampling.',
    'Use the native Power BI project representation for page migration and preserve the M6 reporting model and original P7 destinations. Widen the P6 narrative box at 12 pt to display the original 245 words and clear two inactive visual filters.',
    'workspaces/R7_Integration/M7_Full_Integration_Receipt.md; workspaces/R7_Integration/Evidence/Full/Verification.json; Power BI Desktop 2.160.1151.0 screenshots in Evidence/Full; candidate SHA-256 a63a81c4b2da17bb882c3fee14e975390bea5ecbff17705aad35767dc9968eab.',
    'Use the provisional GroupNo filename pending D4 confirmation.',
    'workspaces/R7_Integration/GroupNo_dataanalytics_Candidate.pbix; workspaces/R7_Integration/M7_Full_Integration_Receipt.md; workspaces/R7_Integration/Evidence/Full/; this SQL log.',
    'PARTIAL',
    'M7 native Windows check covers all eight pages, P4 employee 198 filtering, all 10 P5 employees, P6 full text and 70 categories, P7 navigation and filter retention, and the fixed M6 DAX queries. Verified original 49,008 x 11 data values, hidden P7 column, 20 source-matched measures, no map or placeholder and a clean candidate archive. Repository checker reports the two baseline failures for nonportable D-drive links and the Antigravity archive ignore entry. Independent cross-device UAT and member sign-offs remain open.',
    'Pending M7 publication confirmation, M2 P4–P7 review, M1 native model spot check, M8 independent UAT, and D4.',
    'After M7 confirmation, publish to role/M7 and share the fixed commit and SHA-256 with M8 for U01–U12, M1 for model sampling, and M6 for P7 receipt reconciliation.'
);
