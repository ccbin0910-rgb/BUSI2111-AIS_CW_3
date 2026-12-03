# M5 对 M6 P7 交付的互审回执

**审核日期**：2026-12-03

## 输入（固定版本）

| 项目 | 值 |
| --- | --- |
| 分支与提交 | `role/M6` @ `c8b2b85`（Trace P7 merchant concentration from scoped rankings to postings） |
| 成品 | [v1_P7.pbix](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/c8b2b85/workspaces/R6_P7/v1_P7.pbix) SHA-256 `493110decf5310d9d5a211ce5bd38e467a43d31ef4dc597c94a371fc0076f468` |
| 交接计划 | [M6_Handoff_Plan.md](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/c8b2b85/workspaces/R6_P7/M6_Handoff_Plan.md) 的 M5 节 |
| 证据 | `workspaces/R6_P7/Evidence/` 38–49 号截图及各导出 CSV |

## 自动复核（M5 本地执行，全 PASS）

- PBIX 哈希与交接计划声明一致。
- `verify_p7.py`：12 份 DAX 导出与 M1 固定逐笔数据独立复算一致；49,008 笔、11 个原字段；商户范围 66 组、前五明细 330 条、边界日期 3 个；两页右栏 152 + 160 = 333 词（≤600）。
- `scripts/verify_cw3_repo.py --pbix workspaces/R6_P7/v1_P7.pbix`：13 项检查 FAIL=0、WARN=0。
- `handoff_logs/query_logs.py --check`：14 条 SQL 日志全部通过 schema 校验。
- 备注（设计内）：原模板 P7 备用页保留 `COUNTRY='USA'` 页筛选，M6 已将其用作两国四月/六月固定比较，D3 已登记。

## Power BI Desktop 人工复点（M5 本人操作）

按交接计划 M5 节逐项复点，结果与预期完全一致，**无差异**：

| 步骤 | 预期 | 结果 |
| --- | --- | --- |
| 选 UNITED AIRLINES | 交易 15923，$13,000.00 | 一致 |
| 国家切片选 INT | EURAIL 5 笔 $17,217.00 | 一致 |
| 日期 2018-04-01 至 04-30，点 AIRLINES | 明细仅 30675、31742，合计 $1,025.81 | 一致 |
| 按钮转第二页，点航空 | 六月 40 笔正额 + 2 笔贷记 −$13,067.12 | 一致 |
| 返回首页 | 仍为 INT、四月、83.36% | 一致 |
| 重置并选 IL | 全期 10.39%；IL 笔数 51.84%、净额 38.24% | 一致 |
| 两页右栏可读性 | 常用缩放下文字完整、排名可滚动、交易可选 | 一致 |

未新增截图；复点基线沿用 M6 的 `Evidence/38–49` 固定截图，Desktop 实测与其一致。

## P6 回传（供 M6 复核 M5 的 P6 交付）

| 项目 | 值 |
| --- | --- |
| 分支与提交 | `role/M5` @ `da28006` |
| 成品 | [v1_P6.pbix](v1_P6.pbix) SHA-256 `7febcde6c68ce4b01867753099b26f9d5da16e28bda9d0d01413df082c6d49f7` |
| 散点图证据 | [截图留证.png](截图留证.png)；导出 [P6_Scatter_Desktop_Export.csv](P6_Scatter_Desktop_Export.csv) |
| 70 类别 | [P6_Scatter_Expected_70.csv](P6_Scatter_Expected_70.csv) |
| 英文文案 | [P6_Analysis_Text_EN.md](P6_Analysis_Text_EN.md)，245 词（≤600） |
| 比较脚本 | [compare_p6_export.py](compare_p6_export.py)，70/70 PASS |

已知限制（已登记）：文本框一屏无法完整显示；两个 is-all 空筛选器留待 M7 清理。

## 结论

P7 交付通过 M5 互审，M6 可按本回执登记采纳。
