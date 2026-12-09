INSERT INTO agent_handoff_logs (
    entry_file, created_at, machine_id, member_role, branch_or_worktree,
    ai_tool, ai_usage_scope, task_summary, decision_rationale, evidence_refs,
    assumptions_added, files_changed, verification_status, verification_detail,
    blocking_or_open, next_handoff_note
) VALUES (
    '20261209_2051_SYS_portable_executive_portal.sql', '2026-12-09T20:51:19+08:00', 'Windows-local', 'SYS',
    'codex/portable-portal-release to main',
    'Codex',
    'Read the course and rubric, compared the native source queries and transactions, updated the PBIX, executed local Desktop and concurrent model tests, and prepared the release requested by the user.',
    'Preserve the original workbook at its exact path with a missing-file-only fallback. Correct the year-end audit interactions and fiscal monitoring while preserving the existing report design.',
    'The course starter and candidate contained the same Excel query. The course provides ready-to-analyse transactions. Use the original workbook first and consult the embedded baseline only on DataSource.NotFound. Keep the historical cutoff in the audit, calculate the current fiscal period from posting dates and expose a fiscal-year page filter.',
    'Input 5cd9d175d64bfac9d353dbe780d9c50d948a38b3. Review workspaces/Codex/Executive_Portal_Final/Stress_Test_Report.md and Evidence/validation.json, model_checks.json, model_load.csv and native screenshots.',
    'No attribution of the original path to a named instructor. The group number is unconfirmed. The positive workbook case used an isolated path mirror.',
    'README.md, workspaces/Codex/Executive_Portal_Final/GroupNo_dataanalytics.pbix, Stress_Test_Report.md and Evidence/, and this SQL entry.',
    'PASS',
    'Local Desktop 2.160.1233.0 only. Identical 49008 rows by 11 source fields after refresh. Three repeat full refreshes Ready. Ten source and boundary tests passed, including expected errors for malformed workbooks. Four simultaneous local sessions, 36 scenarios, 3 rounds, 432/432 correct and zero timeouts. Verified 13 pages, 149 visuals, 43 button actions, 50 original DAX expressions, and a real drillthrough for transaction 33874. PBIX SHA-256 717fe7fa09971eace0eef3bf36050838e4c348117e4b5fb6e9d9533f8b8892d9.',
    'Independent second-PC and instructor-environment checks were outside this local test. D4 group number and Moodle filing remain with the group.',
    'Use the final PBIX and stress report under workspaces/Codex/Executive_Portal_Final/. The user authorized direct publication on main. No member receipt or Moodle submission is claimed.'
);
