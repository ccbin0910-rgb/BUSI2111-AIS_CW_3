INSERT INTO agent_handoff_logs (
    entry_file, created_at, machine_id, member_role, branch_or_worktree,
    ai_tool, ai_usage_scope, task_summary, decision_rationale, evidence_refs,
    assumptions_added, files_changed, verification_status, verification_detail,
    blocking_or_open, next_handoff_note
) VALUES (
    '20261204_0155_M8_adopt_m1_m2_and_uat_closeout.sql',
    '2026-12-04T01:55:00+08:00',
    'Windows-M8-Distinct',
    'M8',
    'role/M8',
    'Antigravity',
    'Adopted M1 522331b model spot-check/D3 replay and M2 387f582 P4-P7 independent reviews, executed additional live P7 D1 Airlines trace test, finalized U01-U11 candidate UAT report and 4x25 rubric pre-check, and prepared role/M8 commit and push.',
    'Adopt M1 and M2 receipts, upgrade U10 to PASS, complete M8 technical UAT on M7 candidate, and publish role/M8.',
    'With M1 522331b and M2 387f582 published, all technical development and peer/reconciliation reviews are closed. Keep U04 PARTIAL (P3 220/220 and P2 top-26/total matched; standalone P2 Export Data CSV deferred to final manual click) and keep U02/U12 NOT_RUN rather than fabricating D4 GroupNo, D5 member names, or Moodle upload.',
    'M1 522331b (M1_M7_Desktop_Receipt.md, M7_Candidate_Model_Spotcheck.json); M2 387f582 (M4_P4_P5_Review_Receipt.md, M5_P6_Review_Receipt.md, M6_P7_Review_Receipt.md); M7 ee32e6a (GroupNo_dataanalytics_Candidate.pbix SHA-256 a63a81c4b2da17bb882c3fee14e975390bea5ecbff17705aad35767dc9968eab); Evidence/Full_UAT_P7_D1_Airlines.png; M8_4x25_Rubric_and_Final_Signoff.md.',
    'No D4 GroupNo, D5 member binding, or Moodle upload is assumed.',
    'workspaces/R8_UAT/Evidence/Full_UAT_P7_D1_Airlines.png; workspaces/R8_UAT/M8_Candidate_UAT_Report.md; workspaces/R8_UAT/M8_UAT_Checklist_U01_U12.md; workspaces/R8_UAT/M8_4x25_Rubric_and_Final_Signoff.md; workspaces/R8_UAT/M8_阻塞催办清单_待各成员完成项.md; handoff_logs/entries/20261204_0155_M8_adopt_m1_m2_and_uat_closeout.sql',
    'PARTIAL',
    'Candidate UAT on distinct Windows PC (Power BI Desktop 2.160.1151.0): U01, U03, U05, U06, U07, U08, U09, U10, U11 PASS on GroupNo_dataanalytics_Candidate.pbix; U04 PARTIAL (P3 220/220 + P2 top-26/total 0 mismatches; standalone P2 Export Data CSV deferred); 4x25 rubric technical criteria satisfied. U02 (D4/D5) and U12 (final rename + Moodle upload/reopen) remain NOT_RUN.',
    'Manual only: D4 formal GroupNo & Moodle Coversheet requirement, D5 member mapping, final rename to GroupNo_dataanalytics.pbix, and Moodle upload/download reopen before 2026-12-11 15:00.',
    'Push role/M8 to GitHub; team lead confirms D4/D5, renames ee32e6a candidate to GroupNo_dataanalytics.pbix, runs final reopen/P2 export check, and uploads to Moodle.'
);
