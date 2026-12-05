INSERT INTO agent_handoff_logs (
    entry_file, created_at, machine_id, member_role, branch_or_worktree,
    ai_tool, ai_usage_scope, task_summary, decision_rationale, evidence_refs,
    assumptions_added, files_changed, verification_status, verification_detail,
    blocking_or_open, next_handoff_note
) VALUES (
    '20261205_1725_M8_polished_layout_and_220_reconciliation.sql',
    '2026-12-05T17:25:00+08:00',
    'Windows-M8-Distinct',
    'M8',
    'role/M8',
    'Antigravity',
    'Implemented P1-P5 visual layout polish in isolated M8 candidate GroupNo_dataanalytics_Polished_Candidate.pbix (preserving DataModel, P4/P5 logic, and P6/P7 verbatim), closed U04 with live Desktop 220/220 category reconciliation for both P2 and P3, executed P7 INT+April 2018 and D2 AIRLINES live UIA checks, and published updated M8 UAT closeout and post-UAT optimization guide.',
    'Finalize P1-P5 visual polish, close U04 220-category reconciliation and P7 supplementary interactive checks, and document remaining manual steps.',
    'Cross-PC independent verification confirmed P4/P5 logic is accurate, so no core DAX/filters or P7 fixed-denominator baseline were modified. P1-P5 layout, headers, and table column widths were aligned with P7 styling on an isolated candidate PBIX whose DataModel and P6/P7 JSONs match M7 ee32e6a byte-for-byte. U04 upgraded to PASS after extracting all 220 P2 and 220 P3 rows live with 0 mismatches. Sandbox UIPI blocked synthetic IL bar click and Ctrl+Click page nav injection (statically verified valid); kept overall closeout PARTIAL until D4/D5, 30s human mouse verification of IL/nav, and U12 Moodle upload are completed.',
    'Polished_Candidate/GroupNo_dataanalytics_Polished_Candidate.pbix (SHA-256 40b53f9f33bb2cfacfcf4c5cf9e2c4213e20f6178a04cdd6c97dc4bacf057c9e; DataModel 5028e97884e666e018143851f148b8422f19079e2171c192dd9cb2fd24c7b5f4); Evidence/Polished_UAT_Static_Verification.json; Evidence/Polished_UAT_Data_Reconciliation.json; Evidence/After_UAT_P1..P7*.png; M8_PostUAT_Remaining_Optimizations.md.',
    'No D4 GroupNo, D5 member names, or Moodle upload assumed; P7 fixed US baseline denominator intentionally retained.',
    'workspaces/R8_UAT/Polished_Candidate/GroupNo_dataanalytics_Polished_Candidate.pbix; workspaces/R8_UAT/polish_p1_to_p5_layout.py; workspaces/R8_UAT/verify_polished_static.py; workspaces/R8_UAT/reconcile_polished_uat.py; workspaces/R8_UAT/Evidence/After_UAT_P1..P7*.png; workspaces/R8_UAT/Evidence/After_UAT_P2_Full.csv; workspaces/R8_UAT/Evidence/After_UAT_P3_Full.csv; workspaces/R8_UAT/Evidence/After_UAT_P5.csv; workspaces/R8_UAT/Evidence/Polished_UAT_Static_Verification.json; workspaces/R8_UAT/Evidence/Polished_UAT_Data_Reconciliation.json; workspaces/R8_UAT/M8_Candidate_UAT_Report.md; workspaces/R8_UAT/M8_UAT_Checklist_U01_U12.md; workspaces/R8_UAT/M8_4x25_Rubric_and_Final_Signoff.md; workspaces/R8_UAT/M8_阻塞催办清单_待各成员完成项.md; workspaces/R8_UAT/M8_PostUAT_Remaining_Optimizations.md; handoff_logs/entries/20261205_1725_M8_polished_layout_and_220_reconciliation.sql',
    'PARTIAL',
    'Power BI Desktop 2.160.1151.0 live regression on 40b53f9f...: DataModel byte-identical to ee32e6a; 0 maps, 0 placeholders, 0 page filters; P6 245 words, P7 333 words; U04 PASS (P2 220/220 + 6,876,303.63 and P3 220/220 + 49008/6,876,303.63/140.31, 0 mismatches vs M2 workbook); P4 EMPID 198 cross-filter PASS; P5 10/10 (757,000.38) PASS; P7 INT+April 2018 (83.36%, 21 postings, $4,188.69) and D2 AIRLINES (June credits -$13,067.12, net -$3,540.99) PASS. Synthetic mouse/Ctrl+Click for IL bar and D1/D2 nav buttons blocked by Windows UIPI (visualLink JSON valid).',
    'Human-only: 30s manual mouse verification of D1 IL bar and Ctrl+Click nav buttons before saving; D4 formal GroupNo & AI Coversheet confirmation; D5 member mapping; rename GroupNo_dataanalytics_Polished_Candidate.pbix to <GroupNo>_dataanalytics.pbix and upload/reopen on Moodle before 2026-12-11 15:00.',
    'Confirm D4/D5, verify IL + Ctrl+Click manually, rename GroupNo_dataanalytics_Polished_Candidate.pbix to <GroupNo>_dataanalytics.pbix, and complete U12 Moodle upload and download reopen verification.'
);
