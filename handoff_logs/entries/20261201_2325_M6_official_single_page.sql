INSERT INTO agent_handoff_logs (
    entry_file, created_at, machine_id, member_role, branch_or_worktree, ai_tool,
    ai_usage_scope, task_summary, decision_rationale, evidence_refs, assumptions_added,
    files_changed, verification_status, verification_detail, blocking_or_open, next_handoff_note
) VALUES (
    '20261201_2325_M6_official_single_page.sql',
    '2026-12-01T23:25:30+08:00',
    'Windows-M6',
    'M6',
    'role/M6',
    'OpenAI Codex',
    '对照课程 PBIX 和课堂示例，还原主 P7 版式，在原右栏撰写英文，制作原生视觉并运行 Windows Desktop 实测、DAX 与对账。',
    '将原四张 P7 页合成一张可交互的官方主页面。左侧五张表、两张州排名和一条财年折线对应右栏的国家、城市抽样和航空贷记发现。',
    '同页国家选择取代跨页国家钻取。国家类别与财年折线可切换 USA/INT，美国地理分母固定。两个月按类别追踪正额与贷记，支持回查原票据。',
    'M6 上版 c92f26d5dedc5c9cb3526c13b1dd969af86ff56e。课程主 P7 ReportSectionfc0ac0182030085537c9。M1 b910c966ace096a7b970737e1e0260100275e9d3。M2 f525e815ac090e09356561952ca2df3a45f93547。workspaces/R6_P7/Evidence/20–26、八份 CSV、P7_Verification.dax、M1_D3_Receipt.md。',
    '全期按银行入账日和税前带符号 AMOUNT。城市占比的全美分母为 47,791 笔和 6,626,319.15 美元。右栏陈述默认范围或明确标注的子组，贷记原因待凭证。',
    'workspaces/R6_P7/v1_P7.pbix | workspaces/R6_P7/verify_p7.py | workspaces/R6_P7/README.md | workspaces/R6_P7/M1_D3_Receipt.md | workspaces/R6_P7/M6_Handoff_Plan.md | workspaces/R6_P7/Evidence/20_Single_Page.jpg 至 26_Single_Hotels.jpg | handoff_logs/entries/20261201_2325_M6_official_single_page.sql',
    'PARTIAL',
    '本机 Desktop 2.160.1151.0 实测默认、INT/USA、IL/TX、AIRLINES 和酒店、清除选择。六月航空 40 笔正额 9,526.13 加两笔贷记 −13,067.12 得 −3,540.99。重新执行八段 DAX，七份汇总 2,971 组及两笔原交易的八份 CSV 与证据逐字节一致。M2 两国及 21 个月相符。全文件七页零地图，P7 官方原生右栏 168 词、整页 182 词，P1–P6 定义等于课程原件，前版 PBIX 仅 Report/Layout 内容不同。成品 SHA-256 68333095ac433ef9c1684ef583784934faa81915f1ffba9712bdf974fa7aa627。',
    'M1 的 D3 采纳登记、M6 本人签收、M2 成品英文和 M5 独立复点待回执。M5 的 P6 源文件、M7 集成与 M8 第二台 Windows 验收待交回。',
    'M1 查同页三种国家范围，M2 核数及英文，M5 复点并交回 P6。M6 登记采纳后交 M7 集成一个 P7 页签，M8 验收 M7 固定候选。'
);
