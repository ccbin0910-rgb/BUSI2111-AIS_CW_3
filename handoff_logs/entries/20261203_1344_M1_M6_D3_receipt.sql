INSERT INTO agent_handoff_logs (
 entry_file,created_at,machine_id,member_role,branch_or_worktree,ai_tool,ai_usage_scope,
 task_summary,decision_rationale,evidence_refs,assumptions_added,files_changed,
 verification_status,verification_detail,blocking_or_open,next_handoff_note
) VALUES (
 '20261203_1344_M1_M6_D3_receipt.sql',
 '2026-12-03T13:44:00+08:00',
 'Windows-local',
 'M1',
 'role/M1',
 'OpenAI Codex',
 'Used Power BI Desktop for a read-only open attempt; inspected the fixed artifact, M6 evidence and D3 handoff; documented the M1 decision and remaining test.',
 'Reviewed the fixed M6 P7 artifact and receipts, attempted a local Power BI Desktop open, and recorded the D3 scope decision with evidence.',
 'Adopt the two-country scope and tested M6 interaction design based on M6 fixed-file Desktop evidence and M1 static inspection. Keep the M1 independent retest open because local Desktop rejected the file.',
 'M6 fixed commit c8b2b85647db8580573b1b7789fba8396110f2eb; v1_P7.pbix SHA-256 493110decf5310d9d5a211ce5bd38e467a43d31ef4dc597c94a371fc0076f468; workspaces/R1_Baseline/M1_D3_Receipt_M6_P7.md; Evidence/M6_38_Procurement_Review.jpg; Evidence/M6_42_April_INT.jpg; Evidence/M6_43_Airline_Category_Trace.jpg; Evidence/M6_44_Spending_Drivers.jpg; Evidence/M6_46_Return_April_INT.jpg; Evidence/14_M6_PBIX_OpenFailure_20261203.png.',
 'The copied M6 screenshots are M6-authored evidence from the fixed M6 commit and are not represented as M1-captured Desktop interactions. The local open error does not distinguish an older app version from a damaged file.',
 'workspaces/R1_Baseline/M1_D3_Receipt_M6_P7.md; workspaces/R1_Baseline/HANDOFF_PLAN.md; workspaces/R1_Baseline/Model_Baseline_Freeze.md; workspaces/R1_Baseline/Evidence/14_M6_PBIX_OpenFailure_20261203.png; workspaces/R1_Baseline/Evidence/M6_38_Procurement_Review.jpg; workspaces/R1_Baseline/Evidence/M6_42_April_INT.jpg; workspaces/R1_Baseline/Evidence/M6_43_Airline_Category_Trace.jpg; workspaces/R1_Baseline/Evidence/M6_44_Spending_Drivers.jpg; workspaces/R1_Baseline/Evidence/M6_46_Return_April_INT.jpg; workspaces/R1_Baseline/Evidence/M6_47_Reset.jpg; workspaces/R1_Baseline/Evidence/M6_48_Illinois_Cities.jpg; handoff_logs/entries/20261203_1344_M1_M6_D3_receipt.sql',
 'PARTIAL',
 'Static review of the exact M6 PBIX hash confirmed 49,008x12 table shape (11 original columns plus a hidden label), original baseline data cells, three Scatter measures retained, nine P7 measures, identifier columns unsummarized, and TAX format 0.00. M6 screenshots visually support the two-country default 49,008/$6,876,303.63, INT April 21/$4,188.69, AIRLINES transactions 30675 and 31742/$1,025.81, April/June $407,623.65/$260,943.34 and net change -$146,680.31, return preserving INT/April, and reset to 10.39%. M1 local Desktop refused to open the fixed PBIX and screenshot Evidence/14 records that failure; no refresh or file edits were made. M1 independent Desktop replay and M7 integrated candidate spot check remain unverified.',
 'Compatible Power BI Desktop for M1 replay; M7 full integrated candidate for model and P7 spot check; M8 independent opening and final UAT.',
 'M1 adopts M6 D3 scope findings from M6 evidence with explicit provenance. Keep the local repeat test PARTIAL until a compatible Desktop opens the fixed M6 PBIX. Check the final M7 candidate when published; M8 performs independent UAT.'
);
