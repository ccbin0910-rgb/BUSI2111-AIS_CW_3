INSERT INTO agent_handoff_logs (
 entry_file,created_at,machine_id,member_role,branch_or_worktree,ai_tool,ai_usage_scope,task_summary,decision_rationale,evidence_refs,assumptions_added,files_changed,verification_status,verification_detail,blocking_or_open,next_handoff_note
) VALUES (
 '20261203_1616_M1_M7_desktop_selfaudit.sql',
 '2026-12-03T16:16:18+08:00',
 'Windows-local',
 'M1',
 'role/M1',
 'OpenAI Codex',
 'Power BI Desktop UI replay, screenshot capture, local documentation self-audit.',
 'Completed M1 D3 core interactions on the published M7 candidate and corrected stale M1 status text.',
 'The M7 candidate opens locally, so the older M6 source error cannot justify leaving the final candidate untested. Keep artifact-specific outcomes distinct.',
 'M7 ee32e6acda8305007d503813802e07a040e59766; candidate SHA256 a63a81c4b2da17bb882c3fee14e975390bea5ecbff17705aad35767dc9968eab; M1_M7_Desktop_Receipt.md; Evidence/15-19.',
 'PASS is limited to the specified M7 candidate model and M1 core D3 paths; no M8 cross-machine acceptance assumed.',
 'workspaces/R1_Baseline/README.md; Model_Baseline_Freeze.md; HANDOFF_PLAN.md; M1_D3_Receipt_M6_P7.md; M7_Candidate_Model_Spotcheck.json; M1_M7_Desktop_Receipt.md; Evidence/15-19; this SQL entry',
 'PASS',
 'Desktop opened candidate; default 49008/6876303.63 and 10.39%; INT 1217/249984.48 and 20.61%; INT April 21/4188.69 and 83.36%; navigation buttons activated via Ctrl+Enter to company comparison -146680.31 and back retaining INT April. Candidate report/page definitions show no report filter or second-page filter/old drillthrough binding. Five M1 screenshots saved. No refresh or save; disk hash unchanged.',
 'Old fixed M6 source still fails locally; M8 cross-machine UAT and group D4/D5 remain outside this PASS. Publishing awaits user confirmation.',
 'M6/M7 should use the fixed candidate receipt for adoption and decide whether the old source open error needs further repair. M8 must run independent UAT.'
);
