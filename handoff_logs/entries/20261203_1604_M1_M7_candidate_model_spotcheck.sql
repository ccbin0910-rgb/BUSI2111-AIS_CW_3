INSERT INTO agent_handoff_logs (
 entry_file,created_at,machine_id,member_role,branch_or_worktree,ai_tool,ai_usage_scope,
 task_summary,decision_rationale,evidence_refs,assumptions_added,files_changed,
 verification_status,verification_detail,blocking_or_open,next_handoff_note
) VALUES (
 '20261203_1604_M1_M7_candidate_model_spotcheck.sql',
 '2026-12-03T16:04:03+08:00',
 'Windows-local',
 'M1',
 'role/M1',
 'OpenAI Codex',
 'Fetched M7 final candidate and statically compared its embedded transaction table and model metadata with the M1 fixed baseline.',
 'Completed the requested static model spot check of the published M7 eight-page candidate.',
 'The requested final-candidate model spot check is possible now that M7 published a full eight-page PBIX and fixed receipt; read-only model extraction verifies the specified fields without claiming Desktop interaction replay.',
 'origin/role/M7 commit ee32e6acda8305007d503813802e07a040e59766; GroupNo_dataanalytics_Candidate.pbix SHA-256 a63a81c4b2da17bb882c3fee14e975390bea5ecbff17705aad35767dc9968eab; M7_Full_Integration_Receipt.md; M7_Candidate_Model_Spotcheck.json; PBIXRay 0.15.5 extraction compared with v0_Baseline_Inspected.pbix.',
 'The M7 receipt supplies its own Desktop evidence; this M1 review is static only. It does not close M1 replay of the M6 interaction paths or M8 independent-machine acceptance.',
 'workspaces/R1_Baseline/M1_D3_Receipt_M6_P7.md; workspaces/R1_Baseline/HANDOFF_PLAN.md; workspaces/R1_Baseline/M7_Candidate_Model_Spotcheck.json; handoff_logs/entries/20261203_1604_M1_M7_candidate_model_spotcheck.sql',
 'PARTIAL',
 'Verified candidate hash a63a81c4b2da17bb882c3fee14e975390bea5ecbff17705aad35767dc9968eab; 49,008 rows and 12 model columns (11 original business fields plus hidden P7 category label); all original 11 field values and imported data types match M1 baseline; transaction ID count 49,008 and unique; EMPID, transaction number and ZIP SummarizeBy=2; TAX FormatString=0.00; all three original Scatter formulas match M1 baseline exactly. M1 Desktop M6 interactions remain unverified and M8 cross-machine acceptance remains NOT_RUN.',
 'M1 local Desktop replay of M6 scope/navigation remains unverified; M8 independent final UAT remains NOT_RUN; M7 final candidate Desktop report interactions rely on M7 evidence.',
 'Retain PARTIAL for M1 D3 until its interaction replay is performed. M8 should use the fixed M7 candidate commit and hash for independent UAT.'
);
