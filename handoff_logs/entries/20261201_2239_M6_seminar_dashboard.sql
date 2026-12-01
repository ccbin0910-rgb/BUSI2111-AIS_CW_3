INSERT INTO agent_handoff_logs (
    entry_file, created_at, machine_id, member_role, branch_or_worktree, ai_tool,
    ai_usage_scope, task_summary, decision_rationale, evidence_refs, assumptions_added,
    files_changed, verification_status, verification_detail, blocking_or_open, next_handoff_note
) VALUES (
    '20261201_2239_M6_seminar_dashboard.sql',
    '2026-12-01T22:39:43+08:00',
    'Windows-M6',
    'M6',
    'role/M6',
    'OpenAI Codex',
    '按成员六要求核对课堂记录与示例、制作四页原生 Power BI、整理英文、操作本机 Desktop 测试、执行 DAX 与 Decimal 复算并撰写交接。',
    '更新 P7 总览和国家钻取，新增美国州城市双排名与四月六月类别变动和贷记分析，交回 M1 的 D3 回执。',
    '采用 M2 国家和月份基线。以州与城市联合定位，保留全美分母。按所有活跃类别差额选前三，分别比较正额、贷记和净额。M4 的重复退货员工口径另有范围。',
    'M1 b910c966ace096a7b970737e1e0260100275e9d3，M2 f525e815ac090e09356561952ca2df3a45f93547，M4 88a3136954d0280e1cebde60aec61b5b985acff0。workspaces/R6_P7/README.md、M1_D3_Receipt.md、Evidence/10–19 及八份 CSV。',
    '银行入账日，无附加税，带符号的 AMOUNT。美国占比采用冻结全期间的 47,791 笔和税前净额 6,626,319.15 为分母。州级地理范围包含 DC。实际行程与退票原因需要原始凭证。',
    'workspaces/R6_P7/v1_P7.pbix | workspaces/R6_P7/README.md | workspaces/R6_P7/M6_Handoff_Plan.md | workspaces/R6_P7/M1_D3_Receipt.md | workspaces/R6_P7/P7_Verification.dax | workspaces/R6_P7/verify_p7.py | workspaces/R6_P7/Evidence/ | handoff_logs/entries/20261201_2239_M6_seminar_dashboard.sql',
    'PARTIAL',
    'Desktop 2.160.1151.0 等哈希副本复测直入 49,008 笔及两国钻取 47,791/1,217，IL/TX 双占比、四月与六月航空正额贷记联动。7 份汇总 2,971 组加 2 笔逐行均一致。M2 两国和全部 21 个月吻合。四页文本框 130+63+134+89=416 词，整批 10 页零地图，前六页与课程原件相等。PBIX SHA-256 7d32460c6ffd875ed838e3afa7e523101c9481fcc0e4db5fe5498c2f2059dcef。',
    'M1 对本次回执采纳、M6 本人签收、M2 成品图文复核与 M5 独立桌面回执待收。M5 的 P6 固定成品待回传。M7 人工集成和 M8 跨机验收在后续候选执行。',
    'M1 接收 M1_D3_Receipt.md。M2/M5 并行按 M6_Handoff_Plan.md 核数、复点，M5 交回 P6。M6 登记采纳后交 M7，M7 手工集成并用固定候选交 M8。'
);
