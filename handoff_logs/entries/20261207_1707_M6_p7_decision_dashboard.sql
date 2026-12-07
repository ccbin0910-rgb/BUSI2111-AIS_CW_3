INSERT INTO agent_handoff_logs (
    entry_file, created_at, machine_id, member_role, branch_or_worktree, ai_tool,
    ai_usage_scope, task_summary, decision_rationale, evidence_refs, assumptions_added,
    files_changed, verification_status, verification_detail, blocking_or_open, next_handoff_note
) VALUES (
    '20261207_1707_M6_p7_decision_dashboard.sql', '2026-12-07T17:07:25+08:00', 'Windows-M6', 'M6', 'role/M6', 'OpenAI Codex',
    '使用 Design Partner、Designly 和 AI Graphic Design 的本地设计指导调整原生布局，并以 Better Design 复核两栏英文的可读性。Codex 编制 PBIX、分币复算、结构检查、桌面实测与本次交接。',
    '基于 M8 美化候选生成 M6 的 v2_P7.pbix。采购页比较四月国际前五商户在其余 20 个月的表现；支出页隔离两笔六月航空贷记并展示可追查的原始入账。',
    '四月五商户的份额为 83.36%，同五家在其余 20 个月的份额为 1.30%。剔除两笔六月贷记后公司降幅从 35.98% 变为 32.78%。报表标明样本、分母、证据和采购决策边界。',
    'M1 b910c966ace096a7b970737e1e0260100275e9d3；M2 回执 387f582be4327d77772fe630a5c8daa32fc16de7；M7 ee32e6acda8305007d503813802e07a040e59766；M8 ac8a36f508a2b4fbeba47791eb013cac273efca0；本批 PBIX SHA-256 6cc6be2f91cfee5c89ac43ab45a8fbef640dd131d5e669d030138a618f2cb7b6。复算 CSV 与桌面截图 58–65 见同批 P7_v2_Review_and_Handoff.md。',
    '商户以账单原文识别。只排除 36198、36908 作敏感性比较。两笔等额反向入账相隔 259 天，配对须有机票与退款单；实际节约须有购买量和目的的证据。',
    'workspaces/R6_P7/v2_P7.pbix | workspaces/R6_P7/build_p7_v2.py | workspaces/R6_P7/reconcile_p7_v2.py | workspaces/R6_P7/verify_p7_v2.py | workspaces/R6_P7/Evidence/P7_v2_decision_checks.csv | workspaces/R6_P7/Evidence/58–65_v2_*.jpg (8) | workspaces/R6_P7/P7_v2_Review_and_Handoff.md | workspaces/R6_P7/M6_Handoff_Plan.md | workspaces/R6_P7/P7_Joint_Review_Closeout.md | workspaces/R6_P7/README.md | scripts/verify_cw3_repo.py | handoff_logs/entries/20261207_1707_M6_p7_decision_dashboard.sql',
    'PARTIAL',
    'M6 在 Windows Power BI Desktop 2.160.1233.0 实测双页、IL 到城市、国际全期与四月、商户到单笔、航空拆分和 Ctrl+Enter 往返并保留筛选。49,008 笔核出 89 项数据，两个右栏各 177 词，P7 全部文本框合计 378/600 词；P7 之外 35 个包条目及模型与 M8 原件一致。',
    '历史 v1 的 M2 回执已收到，纠正 20261203_1426_M6_m2_p7_receipt_pending.sql 所载状态。v2 的 M2 增量复核、M7 入选及 M8 另一台 Windows 上的终验和 Ctrl+鼠标点击仍待回执。',
    'M2、M7、M8 从本日志同一提交的 workspaces/R6_P7/P7_v2_Review_and_Handoff.md 各取对应任务，在本人分支写回执和 SQL。M6 按接收方固定提交登记结论。'
);
