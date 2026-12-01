# CW3 多机 Git、成员交接与工作树指南

## 八位组员的日常流程

每位成员在 [AGENTS.md](AGENTS.md) 查本人固定分支及 `workspaces/R*_*/` 目录。以下以 M5 为例：

```bash
git fetch origin
git switch role/M5
git branch -vv
git pull --ff-only origin role/M5
python -X utf8 handoff_logs/query_logs.py --check --summary
```

已有未提交改动时先用 `git status` 检查，不覆盖同学工作。多角色共用一台电脑可为固定分支各开独立 `git worktree`。成员的 AI 必须在该成员的角色分支与目录协助工作；谁用 Codex 或 Antigravity 不改变交接责任。

交付方在本人目录写计划或成果，固定输入提交与文件 SHA-256，附截图、导出 CSV、DAX 或实际测试记录；经本人确认后只暂存本轮文件和新增 SQL 日志，检查 `git diff --cached --stat`，推送本人分支。接收方从固定提交核对输入，将要编辑的 `.pbix` 复制到自己目录，完成复核并给回执。发起方核实结果并结案。可复制 [交接模板](workspaces/HANDOFF_TEMPLATE.md)。

`.pbix`、`.xlsx` 等二进制文件不能用 Git 自动合并内部对象；不要在 OneDrive／网盘实时同步工作中的 `.pbix`。M7 保存独立集成副本并记录每份来源，M8 在另一台 Windows 电脑对同一候选文件摘要执行终验。

## SQL 日志

从仓库根目录运行：

```bash
python -X utf8 handoff_logs/query_logs.py --check --summary
python -X utf8 handoff_logs/query_logs.py --sql "SELECT * FROM v_latest_by_role;"
python -X utf8 handoff_logs/query_logs.py --sql "SELECT * FROM v_open_blockers_and_untested;"
python -X utf8 handoff_logs/query_logs.py --sql "SELECT * FROM v_ai_coversheet_ledger;"
```

`handoff_logs/entries/*.sql` 为只追加记录；本地 SQLite 缓存由脚本重建，不作为共享交付物。未执行的 Power BI 测试不得记为 `PASS`。

## 两个本地 Agent 的辅助工作树

Codex：`D:\.codex\worktrees\cw3-codex\AIS_CW_3`（`agent/codex`）；Antigravity：`D:\.codex\worktrees\cw3-antigravity\AIS_CW_3`（`agent/antigravity`）。这两条分支用于准备或审阅共享资料，不对应真实组员，也不替代 `role/M1`–`role/M8` 的交付、回执及验收。共享材料经接收后集成到 `main`。
