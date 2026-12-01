INSERT INTO agent_handoff_logs (
 entry_file,created_at,machine_id,member_role,branch_or_worktree,ai_tool,ai_usage_scope,task_summary,decision_rationale,evidence_refs,assumptions_added,files_changed,verification_status,verification_detail,blocking_or_open,next_handoff_note
) VALUES (
 '20261201_2158_M1_baseline_closeout.sql',
 '2026-12-01T21:58:37+08:00',
 'Windows-local',
 'M1',
 'role/M1',
 'OpenAI Codex',
 'Power BI Desktop page-context test, saved PBIX re-extraction, fixed M2 receipt reconciliation, documentation and handoff preparation.',
 'Close the four remaining M1 baseline items: USA page evidence, saved data integrity, documentation correction and formal handoff.',
 'A real page-context visual and exact saved-data comparison close the M1 gaps; independent M2 evidence is now available. PASS covers only this M1 closeout, not final group acceptance.',
 'Evidence/11_Page8_USA_Drillthrough.png; Evidence/12_Page8_USA_47791_TemporaryVisual.png; Evidence/13_Page8_Restored_8Pages.png; Saved_Baseline_Verification.json; M2_Receipt_Verification.json; M2 f525e815ac090e09356561952ca2df3a45f93547.',
 'No change to final M6 country scope or M8 acceptance is assumed. PBIX local delta versus 0c89954 is confined to SecurityBindings; DataModel and report-definition members match that published version.',
 'workspaces/R1_Baseline/v0_Baseline_Inspected.pbix; Model_Baseline_Freeze.md; README.md; HANDOFF_PLAN.md; verify_saved_baseline.py; Saved_Baseline_Verification.json; M2_Receipt_Verification.json; Baseline_Summary_Exports/09_Saved_Column_Metadata.csv; Evidence/11-13; 20261201_2158_M1_baseline_closeout.sql',
 'PASS',
 'Desktop temporary table on existing page 8 displayed 47791 using ScatterNumberTransactions under the existing USA drill-through filter. Both temporary edits were undone, restoration screenshot captured, Desktop closed. PBIXRay re-extraction of the closed saved PBIX passed 11 checks: 49008x11 cells exactly equal to original, three DAX measures and Power Query unchanged, eight page names, no maps or temporary table, USA count, ID summarization and TAX FormatString=0.00. M2 script at fixed f525e815 re-run against canonical 94081a5 CSV blobs; all seven reconciliation groups have zero differences. Input CSV SHA256 matches M2 d8e6becdb9e66578f4493b6d19cc53b3e4619434289207fcc4bddbe50872ca56. Delivered PBIX SHA256 721421d52963c9965e9343a10fd64f5e5cb25d579693ebbbca2409b613c0ec0b.',
 'M6 final scope and completed-dashboard interactions; M8 second-machine baseline receipt and later final UAT; group-leader D5 identity mapping. Desktop version screenshot was not separately archived.',
 'M1 adopts M2 data reconciliation, correcting earlier M1 NOT_RUN wording by this appended record. Use HANDOFF_PLAN.md at this fixed commit; user forwards to M6/M8, who work in their own branches and return fixed evidence. No direct messages have been sent.'
);
