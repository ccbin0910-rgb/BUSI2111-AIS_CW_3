# CW3 自动化校验脚本说明

本目录提供类似 CW2 `technical/test_cw2_access.py` 的 **CW3 静态与合规自动化校验入口**（不替代 Windows Power BI Desktop 的 `DataModel` / 交互 / 跨机人工实测）：

```bash
python -X utf8 scripts/verify_cw3_repo.py
```

也可以在提交前单独检查本地副本 `.pbix`（或导出 JSON 报告）：

```bash
python -X utf8 scripts/verify_cw3_repo.py --pbix "workspaces/R7_Integration/GroupNo_dataanalytics.pbix"
```

## 自动检查项目

1. **Moodle 原件完整性**：对照 `source_manifest.json` 校验 12 个原件的大小与 SHA-256。
2. **SQL 交接日志**：用内存库验证 `handoff_logs/entries/*.sql` 均符合 `handoff_logs/schema.sql`。
3. **Markdown 相对链接**：扫描仓库共享与各角色目录下的 `.md` 文件，确认无失效链接（跳过 `reference/CW2_README_source_20261201.md` 原文备份与本地忽略归档）。
4. **`.pbix` 静态红线检查**：解析 `Assignment_3/` 与 `workspaces/` 下所有 `.pbix` 的 `Report/Layout`：
   - 禁地图检查（发现任何 `map`/`filledMap`/`azureMap`/`shapeMap` 即报错）；
   - Problem 6 散点图保留 `ScatterNumberTransactions >= 100` 筛选器检查；
   - Page 7 预置 `COUNTRY='USA'`（`D3` 陷阱）提示；
   - Problem 6 / Problem 7 文本框英文词数 `<= 600 words` 检查（按含 `Problem 6` 或 `Problem 7` 的页名逐页合计，自动忽略占位提示文本）。若同一题分布在多页，M8 须按 `03` 的 `U10` 汇集全部解释文字，核对该题总词数。
5. **独立洞察草稿词数检查**：如 `workspaces/` 存在 `P6_P7_Narratives*.md`，检查 `## Problem 6` 与 `## Problem 7` 各自 `<= 600 words`。
6. **边界纯度与 `.gitignore` 检查**：确认 `05_AI思考约束边界_课程对齐Prompt.md` 不含 CW1/CW2 规则词，且 `.gitignore` 忽略本地缓存及 Antigravity 运行时归档目录。
