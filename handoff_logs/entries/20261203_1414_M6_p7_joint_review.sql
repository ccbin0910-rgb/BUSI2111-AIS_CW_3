INSERT INTO agent_handoff_logs (
    entry_file, created_at, machine_id, member_role, branch_or_worktree, ai_tool,
    ai_usage_scope, task_summary, decision_rationale, evidence_refs, assumptions_added,
    files_changed, verification_status, verification_detail, blocking_or_open, next_handoff_note
) VALUES (
    '20261203_1414_M6_p7_joint_review.sql', '2026-12-03T14:14:28+08:00', 'Windows-M6', 'M6', 'role/M6', 'OpenAI Codex',
    '核对 M8 催办单、接收方固定 Git 对象及哈希。在 M6 独立副本实测 P6 和 GitHub 下载的 P7，复核交易与词数并整理回执。',
    '冻结两页 P7 作为 M7 集成来源。登记 M1 对 D3 的采纳及本机打开报错、M5 的 P7 桌面互审、待 M2 回执。向 M5、M2、M7 回交 P6 独立数据及版面实测。',
    'M1 已确认两国范围，M5 已逐项回报采购查账及按钮。M6 再下载同哈希 P7 可重开、完成国际四月往返。M2 已有工作簿可校验国家和月度，当前尚无针对本版的独立签收。保留固定 PBIX 使 M7 可并行集成。',
    'M8 891a9b20596555a10ada5fedf6dedf75c5440eea。M6 P7 c8b2b85647db8580573b1b7789fba8396110f2eb。M1 D3 d0c48382e3c49a395cb16622c2d1fd7f39d8244c。M5 回执 ecf08ee869af344125ae5ea6df2f9d8174b3f88f。P6 源 da28006a1b8b0e898772ca74ebbc4eb2b7cd6a70，筛选处置 1921283938ebad4ff2206f8dc4ed4f977f139007。完整文件 SHA-256 见两份回执。',
    'M1 的 Desktop 版本未知，打开失败的根因待查。M5 未附独立截图或分辨率。P6 单屏在 M6 2560×1440、Desktop 153% 的试排副本上成立，M7 与 M8 须在最终候选上复测。',
    'workspaces/R6_P7/P7_Joint_Review_Closeout.md、M5_P6_Review_Receipt.md、README.md、M6_Handoff_Plan.md、M1_D3_Receipt.md、Evidence/50–57、Evidence/P6_M6_Reopened_Scatter.csv | handoff_logs/entries/20261203_1414_M6_p7_joint_review.sql',
    'PARTIAL',
    'M6 Desktop 2.160.1151.0 x64 重开 GitHub 原件，P7 SHA-256 493110decf5310d9d5a211ce5bd38e467a43d31ef4dc597c94a371fc0076f468。公司与国际读数、国际四月交易 30675 和 31742、两国净变动 −146680.31 及返回 83.36% 已实测。12 份 DAX、66/330/3 组商户结果及 M2 原工作簿两国和 21 月通过。右栏 152+160=312 词，含页眉 333 词。六月航空 40 笔正额、2 笔贷记。P6 四方对账及本机 DAX 导出 70/70 匹配，245 词、两项量化发现，保留 12pt 的试排可一屏读完。',
    'M2 分支 953cfbdc7cebc5afe103d91eb428672c1fe477a1 尚缺新版 P7 数值和英文回执。M1 本机需补测。M7 完整候选、M8 U08/U10/U11 待回。M2 催办短消息已备供 M6 本人转发。',
    'M7 按冻结 P7 哈希迁移两页、隐藏标签和九个度量，重绑按钮并回传候选。M6 收到 M2 独立回执后登记采纳或改版并通知 M7。M5、M2 接收 P6 互审，M7 复现一屏排版，M8 验收候选。'
);
