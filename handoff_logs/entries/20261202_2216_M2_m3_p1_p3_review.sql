INSERT INTO agent_handoff_logs (
    entry_file, created_at, machine_id, member_role, branch_or_worktree,
    ai_tool, ai_usage_scope, task_summary, decision_rationale, evidence_refs,
    assumptions_added, files_changed, verification_status, verification_detail,
    blocking_or_open, next_handoff_note
) VALUES (
    '20261202_2216_M2_m3_p1_p3_review.sql', '2026-12-02T22:16:37+08:00',
    'Mac-M2', 'M2', 'role/M2', 'OpenAI Codex',
    'Assisted independent Decimal CSV reconciliation, read-only extraction and comparison of embedded PBIX data and report definitions, and preparation of the receipt.',
    'Review the fixed M3 P1-P3 PBIX and P2/P3 CSV delivery.',
    'Compare M3 exports to independent transaction-level calculations and the published M2 workbook while preserving the distinction between offline checks and Desktop execution.',
    'M3 d95d82ca4917ce37e441d7decb133b185d67a0ca; M1 b910c966ace096a7b970737e1e0260100275e9d3; M2 f525e815ac090e09356561952ca2df3a45f93547; candidate SHA-256 3b52fc0b1b6f20998d67aed8a91969ba30c9f411db7dc870911709f42640340e.',
    'None.',
    'workspaces/R2_Reconciliation/M3_P1_P3_Review_Receipt.md; workspaces/R2_Reconciliation/M3_P2_P3_Category_Comparison.csv; this entry.',
    'PARTIAL',
    'Verified 220 unique categories per export with zero count, cent-level amount or rounded average differences where applicable, and no position differences in either sort. CRLF reconstruction matches both reported CSV hashes. Independently matched all 49008 x 11 embedded source values to M1, all four new DAX measures to the manifest, P1-P3 field bindings, and stored P2/P3 descending sort. P1 expected 49008 / 6876303.63 / 140.31 / 464.',
    'M3 skipped Desktop screenshots. M2 did not run Power BI Desktop. Runtime displays and independent Desktop re-export remain unverified.',
    'M3 can accept the scoped checks. M7 can integrate the hash-verified PBIX and check rendered P1 cards, P2/P3 tables, filters and re-exports on Windows. M8 independently verifies the integrated candidate.'
);
