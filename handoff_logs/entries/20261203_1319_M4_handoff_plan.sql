INSERT INTO agent_handoff_logs (
entry_file,created_at,machine_id,member_role,branch_or_worktree,ai_tool,ai_usage_scope,
task_summary,decision_rationale,evidence_refs,assumptions_added,files_changed,
verification_status,verification_detail,blocking_or_open,next_handoff_note)
VALUES (
'20261203_1319_M4_handoff_plan.sql','2026-12-03T13:19:21+08:00','Windows-local','M4','role/M4','OpenAI Codex',
'Read M8 feedback, verified pinned artifact hashes, and drafted handoff tasks.',
'Prepare P4 and P5 handoff for M2 review and M7 integration.',
'Address the M4 blocker identified by M8 before cross-machine acceptance.',
'M8 891a9b2; M4 88a3136; M2 f525e81; HANDOFF_PLAN.md includes pinned file hashes.',
'No additional accounting assumptions.',
'workspaces/R4_P4_P5/HANDOFF_PLAN.md; this SQL entry.',
'DOCS_ONLY','All eight inputs were checked against the pinned Git objects; PBIX matches the M8 SHA-256. Prior Desktop execution is documented in the original delivery receipt.',
'M2 review, M7 integration and M8 U05/U06 remain pending.',
'Send the fixed plan link to M2 and M7 after publication.');
