INSERT INTO agent_handoff_logs (
 entry_file,created_at,machine_id,member_role,branch_or_worktree,ai_tool,ai_usage_scope,
 task_summary,decision_rationale,evidence_refs,assumptions_added,files_changed,
 verification_status,verification_detail,blocking_or_open,next_handoff_note
) VALUES (
 '20261203_1555_M1_M6_mashup_error_diagnostic.sql',
 '2026-12-03T15:55:11+08:00',
 'Windows-local',
 'M1',
 'role/M1',
 'OpenAI Codex',
 'Inspected Power BI Desktop copied error details and clarified the M1 D3 receipt without claiming a successful replay.',
 'Clarified the M1 D3 receipt with the copied Power BI Desktop MashupValidationError details.',
 'The local app and the M6 receipt report the same Desktop build, but only the M6 PBIX fails locally; MashupValidationError does not establish whether the artifact or environment caused the failure.',
 'M6 fixed commit c8b2b85647db8580573b1b7789fba8396110f2eb; PBIX SHA-256 493110decf5310d9d5a211ce5bd38e467a43d31ef4dc597c94a371fc0076f468; copied dialog details Product Version 2.160.1151.0 (26.11)+fa98583fc25e3043c51ca825580d994cef5089a2 (x64), PowerBINonFatalError_ErrorCode MashupValidationError; Evidence/14_M6_PBIX_OpenFailure_20261203.png.',
 'The generic Mashup host stack did not identify a query or inner exception. No conclusion that the PBIX is corrupt or version-incompatible is drawn.',
 'workspaces/R1_Baseline/M1_D3_Receipt_M6_P7.md; workspaces/R1_Baseline/HANDOFF_PLAN.md; handoff_logs/entries/20261203_1555_M1_M6_mashup_error_diagnostic.sql',
 'PARTIAL',
 'Read copied error details: MashupValidationError; local Power BI Desktop 2.160.1151.0 x64 also opens M1 baseline, while the exact M6 PBIX remains refused. The M6 receipt records the same Desktop version. No query name or inner exception was exposed. M1 Desktop interaction replay remains unverified; M8 cross-machine acceptance remains NOT_RUN; M7 final candidate model spot check is pending its publication.',
 'Root cause of M6 PBIX open failure unknown; M1 replay, M7 integrated candidate inspection and M8 cross-machine acceptance remain open.',
 'Keep D3 status PARTIAL, retain M6 screenshot provenance, and do not label M1 replay or M8 cross-machine acceptance complete. Check M7 full candidate when published.'
);
