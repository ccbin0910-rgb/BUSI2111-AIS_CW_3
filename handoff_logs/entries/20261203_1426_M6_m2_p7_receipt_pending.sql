INSERT INTO agent_handoff_logs (
    entry_file, created_at, machine_id, member_role, branch_or_worktree, ai_tool,
    ai_usage_scope, task_summary, decision_rationale, evidence_refs, assumptions_added,
    files_changed, verification_status, verification_detail, blocking_or_open, next_handoff_note
) VALUES (
    '20261203_1426_M6_m2_p7_receipt_pending.sql', '2026-12-03T14:26:14+08:00', 'Windows-M6', 'M6', 'role/M6', 'OpenAI Codex',
    '检查远端 M2 角色分支、固定提交、角色目录和交接日志，将实际待回执状态并入现有 M6 联审记录与交接计划。',
    'M2 尚缺针对 c8b2b85 双页 P7 的独立复核回执，已在 M6 仓库文件登记责任人、回执路径、验收内容和查收方式。',
    '依成员六要求由仓库公开该待办。M2 在本人角色分支交回，M6 依固定提交登记处置，M7、M8 可直接读取同一记录。',
    '前次 M6 记录 e3af737672ced5114dd8aac7bc3d123d17295b84 与 20261203_1414_M6_p7_joint_review.sql。核对 origin/role/M2 953cfbdc7cebc5afe103d91eb428672c1fe477a1。原派单和 P7 文件来自 c8b2b85647db8580573b1b7789fba8396110f2eb，PBIX SHA-256 493110decf5310d9d5a211ce5bd38e467a43d31ef4dc597c94a371fc0076f468。',
    'None',
    'workspaces/R6_P7/P7_Joint_Review_Closeout.md | workspaces/R6_P7/M6_Handoff_Plan.md | handoff_logs/entries/20261203_1426_M6_m2_p7_receipt_pending.sql',
    'PARTIAL',
    'git fetch 与 ls-remote 确认 M2 提交。逐项检查该提交角色目录、M2 的两个 SQL 条目和角色交付历史。已存在的独立复核回执针对 M3，P7 专项数值及两页英文仍待 M2 独立验收。',
    'M2 待提交 workspaces/R2_Reconciliation/M6_P7_Review_Receipt.md，独立复核结论待定。M7 可先集成冻结文件。',
    'M2 按固定计划在 role/M2 推送回执和 SQL。M6 按固定提交核对并在 P7_Joint_Review_Closeout.md 的 m2-followup 节登记结果，M7 与 M8 从该节取证。'
);
