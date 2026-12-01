INSERT INTO agent_handoff_logs (
 entry_file,created_at,machine_id,member_role,branch_or_worktree,ai_tool,ai_usage_scope,
 task_summary,decision_rationale,evidence_refs,assumptions_added,files_changed,
 verification_status,verification_detail,blocking_or_open,next_handoff_note
) VALUES (
 '20261201_1940_M1_baseline_d1_d3.sql',
 '2026-12-01T19:40:00+08:00',
 'Windows-local','M1','role/M1','OpenAI Codex',
 'Inspected the supplied starter PBIX, extracted its cached model data read-only, independently aggregated the rows with Decimal arithmetic, ran read-only DAX queries in Power BI Desktop, and prepared M1 baseline files and exports.',
 'Inspected and reconciled the starter PBIX baseline for D1-D3 and prepared M1 handoff artifacts.',
 'The starter report cache allows reproducible analysis without refreshing its embedded source query. Decimal aggregation confirms the pre-tax amount reproduces the assignment example; exact airline matching reproduces the sample employees.',
 'Assignment 3 guide pp.3-5; workspaces/R1_Baseline/Model_Baseline_Freeze.md; Data_Verification.json; Desktop_Validation.dax; Evidence/; Baseline_Summary_Exports/; PBIX input SHA-256 6b228bb0060bf57709c0b79d0822f531dcb376de975273caf681e3dfb65ddc26.',
 'Member 1 assignment is the proposed repository role; actual member-to-role identity remains D5 pending. Power BI Desktop visual-interaction and independent M2/M8 review remain outstanding.',
 'workspaces/R1_Baseline/v0_Baseline_Inspected.pbix; workspaces/R1_Baseline/Model_Baseline_Freeze.md; workspaces/R1_Baseline/Baseline_Summary_Exports/; workspaces/R1_Baseline/Data_Verification.json; workspaces/R1_Baseline/Desktop_Validation.dax; workspaces/R1_Baseline/Evidence/; handoff_logs/entries/20261201_1940_M1_baseline_d1_d3.sql.',
 'PARTIAL',
 'PBIXRay extracted 49,008 x 11 model rows; Decimal checks passed for row count, amount, rounded average, cardholders, category and country reconciliation, unique transaction IDs, airline example employee counts, and identifier no-summarization metadata. Power BI Desktop DAX queries ran successfully for global KPI, country split, airline employee counts, and INFO.VIEW.MEASURES. D1-D3 model facts are documented. TAX was set to two displayed decimal places in the Desktop session; saving after this change and reopening was not confirmed. Desktop column screenshots, page visual filter/interactions, M2 independent reconciliation, and M8 second-machine opening are NOT_RUN.',
 'D5 actual member-role mapping; M2 independent reconciliation; M6 decision and drill-through verification for COUNTRY=USA; M8 independent open and receipt.',
 'Review the fixed source commit and M1 outputs; M2 should independently reconcile global/category/country/FY17-18/airline exports. M1 still needs to save and reopen the PBIX after TAX formatting, capture Column tools settings and page drill-through evidence, then M2/M8 should sign off. Keep unperformed checks as NOT_RUN.'
);
