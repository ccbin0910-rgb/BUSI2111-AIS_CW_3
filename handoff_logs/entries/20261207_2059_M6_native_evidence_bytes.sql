INSERT INTO agent_handoff_logs (
    entry_file, created_at, machine_id, member_role, branch_or_worktree, ai_tool, ai_usage_scope, task_summary, decision_rationale, evidence_refs, assumptions_added, files_changed, verification_status, verification_detail, blocking_or_open, next_handoff_note
) VALUES (
    '20261207_2059_M6_native_evidence_bytes.sql',
    '2026-12-07T20:59:05+08:00',
    'Windows-M6',
    'M6',
    'role/M6',
    'OpenAI Codex',
    'Checked Git newline filtering against native CSV hashes and added role-local attributes.',
    'Preserve the exact bytes of the eight native CSV evidence files during checkout.',
    'The repository uses text=auto and Windows autocrlf; native Desktop/engine exports must retain their recorded SHA-256 across recipients. Scope the exception to this delivery folder.',
    'Supplement to 20261207_2056_M6_integrated_review_design.sql. Integrated_Review/Evidence/native_checks.json and capture_manifest.json record native export hashes.',
    'None',
    'workspaces/R6_P7/Integrated_Review/.gitattributes; workspaces/R6_P7/Integrated_Review/Evidence/repository_checks.txt; handoff_logs/entries/20261207_2059_M6_native_evidence_bytes.sql',
    'PASS',
    'All eight CSVs have identical Git filtered/unfiltered blob hashes; the seven query export file hashes match native_checks.json and the Desktop handoff hash is recorded in capture_manifest.json. PBIX bytes are unchanged.',
    'Overall delivery remains PARTIAL pending M2 independent review, M7 integration, M8 second-machine UAT and local publication confirmation.',
    'Keep the scoped .gitattributes with this delivery so native evidence hashes remain reproducible. Follow Integrated_Review/Handoff.md.'
);
