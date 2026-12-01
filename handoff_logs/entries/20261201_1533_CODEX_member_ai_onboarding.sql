INSERT INTO agent_handoff_logs (
 entry_file,created_at,machine_id,member_role,branch_or_worktree,ai_tool,ai_usage_scope,
 task_summary,decision_rationale,evidence_refs,assumptions_added,files_changed,
 verification_status,verification_detail,blocking_or_open,next_handoff_note
) VALUES (
 '20261201_1533_CODEX_member_ai_onboarding.sql',
 '2026-12-01T15:33:36+08:00',
 'Windows-local','SYS','agent/codex','OpenAI Codex',
 'Compared CW2 and CW3 onboarding, prepared an eight-member AI starter guide, and recorded source provenance; no Power BI file was edited.',
 'Compared CW2 AI onboarding text, backed up its original README byte for byte, and adapted a CW3 tutorial for all eight members.',
 'CW2 local-Agent, web-AI and four-rule structure is reusable, but its Access files, role branch suffixes and testing statements must be replaced with CW3 Power BI inputs and role/M1 to role/M8 branches.',
 'CW2 README.md at commit a86aa039ad6cea0b2a87fad2632d5807fed79918; Git blob c3f3aa787b31af29a8066a9ac52b5d3998c13754; CW3 AGENTS.md, README.md, 03 SOP and 05 AI boundary at c76d5b7138310622cc2713399666e948849620ac.',
 'Member-to-role assignments remain pending D5; tutorial examples do not claim real member participation or Power BI Desktop results.',
 'reference/CW2_README_source_20261201.md; reference/README.md; AI_AGENT_ONBOARDING.md; README.md; AGENTS.md; workspaces/README.md; workspaces/R1_Baseline through R8_UAT README.md; this SQL entry.',
 'DOCS_ONLY',
 'Original CW2 source backed up with matching Git blob SHA c3f3aa7. Current CW3 relative Markdown links and query_logs.py --check --summary were checked this round. Adapted documentation only; no Power BI Desktop or member task was executed.',
 'D1-D5 and real group-member assignments remain open.',
 'After the shared tutorial is published to the team branches, each member should open AI_AGENT_ONBOARDING.md, fill their own role and branch, then use fixed-version handoffs and actual verification evidence.'
);
