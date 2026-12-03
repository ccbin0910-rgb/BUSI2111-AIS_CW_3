INSERT INTO agent_handoff_logs (
    entry_file, created_at, machine_id, member_role, branch_or_worktree,
    ai_tool, ai_usage_scope, task_summary, decision_rationale, evidence_refs,
    assumptions_added, files_changed, verification_status, verification_detail,
    blocking_or_open, next_handoff_note
) VALUES (
    '20261203_1906_M2_review_m4_m5_m6.sql', '2026-12-03T19:06:15+08:00',
    'Mac-M2', 'M2', 'role/M2', 'OpenAI Codex',
    'Assisted Decimal recomputation from the fixed CSV, static PBIX and DAX comparison, English review and drafting an optional condensed P6 version.',
    'Independently review M4 P4-P5, M5 P6, and M6 P7 under the M8 blocker checklist.',
    'Use the fixed M1 raw transactions and published M2 workbook to verify colleague exports. Check embedded content in the fixed source files and the M7 eight-page candidate.',
    'M8 891a9b20596555a10ada5fedf6dedf75c5440eea; M1 b910c966; M2 f525e815; M4 88a31369; M5 da28006a; M6 c8b2b856; M7 ee32e6ac. Exact source hashes in the three receipts.',
    'None.',
    'workspaces/R2_Reconciliation/M4_P4_P5_Review_Receipt.md; workspaces/R2_Reconciliation/M5_P6_Review_Receipt.md; workspaces/R2_Reconciliation/M6_P7_Review_Receipt.md; this entry.',
    'PARTIAL',
    'All assigned offline checks matched. P4 three qualified employees and 29 refund details; P5 ten over-limit employees with cent-level amounts and order matched. P6 70 categories matched and 245 words approved; 122-word alternative provided if needed. P7 10.39%, 20.61%, 83.36%, 94.35%, 59.34%, net change -146680.31 and June credits -13067.12 matched; 333 total words and both source page texts preserved in M7. Embedded original transaction columns and the reviewed measures match.',
    'No independent Windows Desktop rendering or interaction test by M2. P6 screen readability and P7 navigation on the final candidate remain in the M8 UAT scope.',
    'Share the fixed M2 receipts with M4, M5, M6 and M7. M6 can record adoption of data and English. M8 should perform the documented Windows UAT on the M7 candidate.'
);
