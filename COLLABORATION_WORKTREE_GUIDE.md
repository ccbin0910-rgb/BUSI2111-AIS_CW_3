# CW3 工作树协作指南

主仓库：D:\AIS_CW_3（main，原件与共享规则）
Codex：D:\.codex\worktrees\cw3-codex\AIS_CW_3（agent/codex）
Antigravity：D:\.codex\worktrees\cw3-antigravity\AIS_CW_3（agent/antigravity）

## 日常操作

1. 各 Agent 打开分给自己的工作树，不在主仓库或对方工作树中写工作稿。
2. 在自己的目录下复制 Assignment_3/Group Project Assignment 3 - POWER BI FILE.pbix，形成独立工作副本。
3. 文本和每轮新增的 .sql 交接日志可以通过 Git 合并；.pbix、.xlsx、.accdb 等二进制成果由一人负责集成，不能指望 Git 自动合并内部对象。
4. 每轮结束运行 python -X utf8 handoff_logs/query_logs.py --check --summary，并给用户列出文件、分支、验证结果、阻碍和下一步。
5. GitHub origin：https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3.git 。main 为共享基线，agent/codex 与 agent/antigravity 为两位 Agent 的分支，role/M1–M8 为八位成员预留的工作分支。后续发布按 AGENTS.md 的确认规则执行。

C:\Users\Larry_Lin\.codex 是指向 D:\.codex 的目录链接；请优先用上面的 D 盘路径打开工作树。
