INSERT INTO agent_handoff_logs (
    entry_file, created_at, machine_id, member_role, branch_or_worktree, ai_tool,
    ai_usage_scope, task_summary, decision_rationale, evidence_refs, assumptions_added,
    files_changed, verification_status, verification_detail, blocking_or_open, next_handoff_note
) VALUES (
    '20261202_1006_M6_spend_movement.sql',
    '2026-12-02T10:06:05+08:00',
    'Windows-M6',
    'M6',
    'role/M6',
    'OpenAI Codex',
    '在 M1 冻结模型和 M2 固定口径下复算类别贡献，制作原生 Power BI 视觉、六个度量值和一个显示列，撰写两页右栏英文并执行 Desktop 与逐笔核对。',
    '启用官方备用 P7 页分析财年末支出驱动，将三行降幅表扩为 155 类七列，加入正负瀑布、三个金额卡和可选类别的收支明细。首页加入国家净额占比圆环。',
    '官方左图右文版式容纳两项查账任务。公司净降幅掩盖 73 类增长；将所有减少额、增长额、净变化分别显示。保持比较表的公司基准可避免选择六月端点时错误缩小分母。',
    'M1 b910c966ace096a7b970737e1e0260100275e9d3。M2 f525e815ac090e09356561952ca2df3a45f93547。M6 旧单页 6382393e2cae54031c8b1864325d64699d975bed。workspaces/R6_P7/Evidence/27–37、Category_Bridge.csv、Movement_Totals.csv、P7_Model_Audit.json、九段 DAX 与模型定义。',
    '按银行入账日及税前带符号 AMOUNT 比较 2018 年四月与六月。增长类别的净降幅贡献为负，短标签逐笔对应原分类。贷记原因需要票据。',
    'workspaces/R6_P7/v1_P7.pbix | P7_Spend_Movement_Measures.dax | P7_Verification.dax | verify_p7.py | README.md | M1_D3_Receipt.md | M6_Handoff_Plan.md | Evidence/27–37、Category_Bridge.csv、Movement_Totals.csv、P7_Model_Audit.json | handoff_logs/entries/20261202_1006_M6_spend_movement.sql',
    'PARTIAL',
    '本机 Windows Power BI Desktop 2.160.1151.0 x64 重新打开等哈希成品。已复点国家圆环、IL/TX、瀑布航空与其他、六月端点、反向排序和助听器商户明细。九个 DAX 导出用 Decimal 独立复算，M2 两国及 21 月相符。82 类 −233202.27 与 73 类 +86521.96 合计 −146680.31；前三占净减 94.35%、占全部减少额 59.34%。重开模型的 49008 笔 11 原字段与 M1 逐笔一致，220 类标签一一对应。三个原始度量值、分区与关系已逐项比较，P1–P6 页面与 Moodle 模板一致。两页右栏 149/160 词，含页眉 333 词。成品 SHA-256 6e197e5bbf1b2fffb7a2991c53c17dcb2a6f60704ef8cc30c289b8e79bcc1885。',
    'M6 本人签收、M1 D3 登记、M2 独立核数及英文、M5 复点与 P6 来源、M7 集成和 M8 第二台 Windows 验收待回传。',
    'M1、M2、M5 按计划并行回执给 M6。M7 将一个隐藏显示列、六个度量和两个 P7 页签一并移入候选，M8 在另一台 Windows 验收。M6 收到固定结果后登记采纳或补测。'
);
