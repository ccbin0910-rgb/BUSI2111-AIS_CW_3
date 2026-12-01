# CW3 工作树协作指南

主仓库：D:\AIS_CW_3（main，原件与共享规则）
Codex：D:\.codex\worktrees\cw3-codex\AIS_CW_3（agent/codex）
Antigravity：D:\.codex\worktrees\cw3-antigravity\AIS_CW_3（agent/antigravity）

## 日常操作

1. 各 Agent 打开分给自己的工作树，不在主仓库或对方工作树中写工作稿。
2. 在自己的目录下复制 Assignment_3/Group Project Assignment 3 - POWER BI FILE.pbix，形成独立工作副本。
3. 文本和每轮新增的 .sql 交接日志可以通过 Git 合并；.pbix、.xlsx、.accdb 等二进制成果由一人负责集成，不能指望 Git 自动合并内部对象。
4. 每轮结束运行 python -X utf8 handoff_logs/query_logs.py --check --summary，并给用户列出文件、分支、验证结果、阻碍和下一步。
5. 当前没有 CW3 GitHub origin。建立远端后，先确认地址与权限，再按主仓库 AGENTS.md 的确认规则发布。

C:\Users\Larry_Lin\.codex 是指向 D:\.codex 的目录链接；请优先用上面的 D 盘路径打开工作树。

