INSERT INTO agent_handoff_logs (
entry_file,created_at,machine_id,member_role,branch_or_worktree,ai_tool,ai_usage_scope,
task_summary,decision_rationale,evidence_refs,assumptions_added,files_changed,
verification_status,verification_detail,blocking_or_open,next_handoff_note)
VALUES (
'20261201_2213_M4_p4_p5_desktop.sql','2026-12-01T22:13:00+08:00','Windows-local','M4','role/M4','OpenAI Codex',
'Built measures and visuals in Power BI Desktop, tested selection, exported all three tables, and reconciled the exports.',
'Completed P4 airline returns and P5 fiscal-year overspend on local copy.',
'Used signed pretax AMOUNT and bank posting dates, following M2.',
'M1 0c89954, M2 f525e81, local PBIX SHA-256 5656DA3B2360547455F019379B19EDD21EA4F0D071B231E7840700B6041D2A44. Three Desktop CSV exports and three Desktop screenshots in workspaces/R4_P4_P5.',
'No additional accounting assumptions. Comparison of USD values to cents.',
'workspaces/R4_P4_P5/v1_P4_P5.pbix, DAX source, expected and Desktop CSVs, Desktop screenshots, this entry.',
'PASS','Local Desktop: 348/20, 362/6, 198/3. Selecting 198 filtered to 9124, 33878, 33879. All 29 refund details and all 10 sorted over-limit rows reconcile.',
'M2 independent page review, M7 integration and M8 cross-machine acceptance remain external.',
'Prepared local files only; publication and member handoff pending user instruction.');
