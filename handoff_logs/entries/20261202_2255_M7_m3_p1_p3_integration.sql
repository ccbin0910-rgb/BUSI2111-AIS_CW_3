INSERT INTO agent_handoff_logs (
    entry_file, created_at, machine_id, member_role, branch_or_worktree,
    ai_tool, ai_usage_scope, task_summary, decision_rationale, evidence_refs,
    assumptions_added, files_changed, verification_status, verification_detail,
    blocking_or_open, next_handoff_note
) VALUES (
    '20261202_2255_M7_m3_p1_p3_integration.sql', '2026-12-02T22:55:57+08:00', 'Windows-M7', 'M7', 'role/M7',
    'OpenAI Codex',
    'Verified fixed files, inspected PBIX model and page definitions, reconciled M2 workbook and M3 exports, operated Power BI Desktop to correct P1 display and capture screenshots, and queried the reopened local Desktop engine.',
    'Integrate M3 Problems 1-3 and four measures into the M7 candidate and return the scoped receipt.',
    'Use a separate M7 copy of the M3 PBIX after proving P4-P7 page definitions match the M1 baseline. Turn off abbreviated units for two P1 cards, widen the average card, and save P1 as the opening page.',
    'M3 d95d82ca4917ce37e441d7decb133b185d67a0ca SHA-256 3b52fc0b1b6f20998d67aed8a91969ba30c9f411db7dc870911709f42640340e; M1 b910c966ace096a7b970737e1e0260100275e9d3; M2 workbook f525e815ac090e09356561952ca2df3a45f93547; M2 review 953cfbdc7cebc5afe103d91eb428672c1fe477a1; candidate SHA-256 55d5bcf8456a2c2ec46ddee2c82768e1a9342d464e4eda76d88fea67d62b5397.',
    'No calculation assumptions added. M3 Git CSVs use LF and restore the handoff hashes with CRLF.',
    'workspaces/R7_Integration/v1_M7_P1_P3_Integrated_Candidate.pbix; M3_P1_P3_Integration_Receipt.md; Evidence/P1_Desktop.jpg, P2_Desktop.jpg, P3_Desktop.jpg and P1_P3_Static_and_M2_Reconciliation.json; this log. Local source and backup are under local_inputs/.',
    'PASS',
    'Scoped P1-P3: three pages rendered in Power BI Desktop 2.160.1151.0. The four P1 cards displayed 49008 / 6876303.63 / 140.31 / 464. P2 and P3 bindings and descending sorts verified. M3 visual exports and reopened candidate engine results matched M2 across all 220 categories per problem. Four new measures match M3 and have no same-name collisions with checked M4-M6 versions. Saved candidate DataModel matches M3 byte-for-byte, 49008 by 11 source values equal M1. P1-P3 have no applied filters, zero maps across eight pages.',
    'M8 cross-machine acceptance and fresh export via candidate visual menus remain pending. P4-P7 are outside this round and the P7 starter USA drill-through is retained until M6 integration. Scoped candidate check has zero failures and one P7 warning. Whole-repository checking reproduced two pre-existing clean M7 baseline failures: eight non-portable D drive Markdown links and one missing Antigravity archive ignore rule. M7 member approved publishing this batch.',
    'Verify remote role/M7 and give the M7 member the fixed receipt link to forward to M3. M8 can test this scoped candidate and repeat acceptance on the fully integrated PBIX.'
);
