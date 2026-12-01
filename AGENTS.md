# AIS CW3 多 Agent 协作规则

本文件适用于 D:\AIS_CW_3 主仓库及所有 Git worktree。当前为工作环境规则；CW3 的任务解释、思考边界和组员分工仍待分析与确认。

1. 开工前读 README.md、source_manifest.json、Assignment_3 的指南与评分标准，以及最新 handoff_logs/entries/*.sql。运行 python -X utf8 handoff_logs/query_logs.py --check --summary。
2. Codex 只在 agent/codex 分支的 workspaces/Codex/ 编辑自己的草稿和工作副本；Antigravity 只在 agent/antigravity 分支的 workspaces/Antigravity/ 编辑自己的草稿和工作副本。主仓库 main 保存原件、规则和已合并成果。角色编号尚未分配。
3. Assignment_3、Week_07、Week_08、Lab 中的 Moodle 原件不直接修改。需要编辑 Power BI 文件时，先复制老师提供的 .pbix 到自己的工作目录。两个 Agent 不同时编辑同一 .pbix、.xlsx、.accdb 或其他二进制文件。
4. 区分老师的明文要求、本组推断与待确认假设。未在实际应用中验证的功能不能写成 PASS；记录实际检查、未测范围和已知限制。AI 不虚构组员参与或测试结果。
5. 每轮实质修改新增一条 handoff_logs/entries/*.sql，不修改旧日志，也不提交共用 SQLite 缓存。日志填写 ai_tool、改动、依据、假设、验证与交接重点；运行 --check --summary。
6. 需要对方协助时，写清对方需要的输入版本、任务、交付物和验收依据。由用户或相应 Agent 转达；不要假装已向另一 Agent 发出消息。
7. GitHub 远端已连接至 https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3 。main、agent/codex、agent/antigravity 和 role/M1–M8 已建立。后续发布仍须先列出改动清单并取得用户确认，再 commit/push；未推送不得声称远端已同步。
