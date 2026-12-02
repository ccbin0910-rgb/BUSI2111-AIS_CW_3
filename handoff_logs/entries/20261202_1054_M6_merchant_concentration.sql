INSERT INTO agent_handoff_logs (
    entry_file, created_at, machine_id, member_role, branch_or_worktree, ai_tool,
    ai_usage_scope, task_summary, decision_rationale, evidence_refs, assumptions_added,
    files_changed, verification_status, verification_detail, blocking_or_open, next_handoff_note
) VALUES (
    '20261202_1054_M6_merchant_concentration.sql',
    '2026-12-02T10:54:35+08:00',
    'Windows-M6',
    'M6',
    'role/M6',
    'OpenAI Codex',
    '按组内建议按原交易复算商户集中度，在 Power BI 创建三个显式度量、商户排名、交易追查、两页导航及英文分析。在本机 Desktop 重开实测，与 M1 和 M2 对账并整理交接。',
    '在官方两页 P7 中引入可按国家、入账日选择的前五商户净额和占比，按账单商户或类别查到交易号。从采购复核进入公司支出变动再返回。保留本机两张官方页签名。',
    '选择带符号的税前净额和账单原名称。按国家与月份改变分母，检查少量大额入账对集中度的影响。将州的笔数与净额份额并排以保留全期抽样基准。第二页仍可从净降额追到贷记凭证。',
    '建议 6e8c8fb418bf9874ce65b1c795f2b109d831e509，附件哈希相同。M1 b910c966ace096a7b970737e1e0260100275e9d3。M2 f525e815ac090e09356561952ca2df3a45f93547。前版 M6 0d9fa9f347ba4b0a0c67194aa92c5ca8b55c79e9。workspaces/R6_P7/Evidence/38–49，Merchant_scope.csv、Merchant_top5.csv、Merchant_edge_checks.csv、P7_Model_Audit.json。',
    '相同法律实体可能出现在不同账单名称下。集中度用于选择合同和凭证样本，价格、交易用途及节约成因需要主档和原始凭证支持。分母为零或负数时留空百分比。',
    'workspaces/R6_P7/v1_P7.pbix、P7_Merchant_Measures.dax、P7_Verification.dax、verify_p7.py、README.md、M1_D3_Receipt.md、M6_Handoff_Plan.md、Evidence/38–49、三份 Merchant CSV、P7_Model_Audit.json | handoff_logs/entries/20261202_1054_M6_merchant_concentration.sql',
    'PARTIAL',
    'Windows Power BI Desktop 2.160.1151.0 x64 重开等哈希成品。本机实测按国家、日期、商户和类别查交易、州筛城市、固定公司基准、两页往返与重置。十二份 DAX 导出与原数据复算，含 66 组范围、330 条前五明细和 3 个边界日期，M2 两国及 21 月一致。全期、国际、国际四月分别 10.39%、20.61%、83.36%。国际四月前五各一笔。核对 15923、30675、31742。第二页净变化 −146680.31，六月航空净额 −3540.99。重开模型 49008 笔 11 原字段逐笔一致。相对前版仅加 3 度量。两页右栏 152／160 词，含页眉 333 词。成品 SHA-256 493110decf5310d9d5a211ce5bd38e467a43d31ef4dc597c94a371fc0076f468。',
    'M6 已确认将本次角色成果提交并推送。M1 对新版 D3 登记、M2 独立复算与英文、M5 复点和 P6 文件、M7 集成、M8 第二台 Windows 验收待回传。',
    'M1、M2、M5 并行按固定计划回 M6。M7 纳入九个 P7 度量及隐藏标签、双向导航和各图筛选，提交候选给 M8。M6 收到各角色固定回执后登记采纳或补测。'
);
