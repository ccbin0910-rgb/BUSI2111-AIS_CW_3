INSERT INTO agent_handoff_logs (
    entry_file, created_at, machine_id, member_role, branch_or_worktree, ai_tool,
    ai_usage_scope, task_summary, decision_rationale, evidence_refs, assumptions_added,
    files_changed, verification_status, verification_detail, blocking_or_open, next_handoff_note
) VALUES (
    '20261201_2157_M6_p7_dashboard.sql',
    '2026-12-01T21:57:57+08:00',
    'Windows-M6',
    'M6',
    'role/M6',
    'OpenAI Codex',
    '依用户认领的 M6 角色制作原生 P7 页面、调整 M2 英文、操作本机 Power BI、使用只读 DAX 和 Decimal 交叉复核，编制交接证据。',
    '交付 P7 总览和国家钻取页，移除备用页固定 USA 值；记录本机验收并发起 M2、M5、M7 交接。',
    '沿用 M2 的财年与国家主题，分开 21 个月与完整财年的范围；保留原模型和日期表，使用兼容现有仓库检查的报表格式。',
    'M1 0c89954ef99ae74379c21cec4a8cf9951b290b58；M2 f525e815ac090e09356561952ca2df3a45f93547；workspaces/R6_P7/README.md、Evidence/01–09 截图与三个 CSV、P7_Verification.dax。',
    '全期国家比较基于 USA/INT 两个实际编码。对账使用带退款的税前净额；财月按银行入账日。本人确认前不代签独立验收。',
    'workspaces/R6_P7/v1_P7.pbix | workspaces/R6_P7/README.md | workspaces/R6_P7/M6_Handoff_Plan.md | workspaces/R6_P7/P7_Verification.dax | workspaces/R6_P7/verify_p7.py | workspaces/R6_P7/Evidence/ | handoff_logs/entries/20261201_2157_M6_p7_dashboard.sql',
    'PARTIAL',
    'Power BI Desktop 2.160.1151.0 实测直接入明细 49008 笔、从 USA/INT 分别钻入 47791/1217；国家切片联动及复位、四月六月点击均正确。DAX 导出对原始交易复算 574 组零差异；与 M2 两国和 12 个月对齐。两段正文 100 词、两页文本框合计 192 词，8 页零地图。模型字节与 M1 相同。交付 PBIX SHA-256 e966a78239dcfa59b0fac516aebcd8ead054be936959a54642c3601b68cd5c59。',
    '待 M6 本人验收、M2 英文与数字回执、M5 独立交互回执；M5 的 P6 固定交付待收；M7 集成与 M8 跨机验收尚待执行。',
    'M2/M5 按 M6_Handoff_Plan.md 并行复核；M6 记录回执及采纳结论后交 M7 手工集成，M7 回归后交 M8。'
);
