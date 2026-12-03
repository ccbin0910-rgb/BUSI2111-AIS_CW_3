# M5 · Problem 6 核验报告

状态：`PARTIAL / KNOWN_LIMITATION`。数据、散点筛选、导出比对、文本粘贴已通过；文本框在 12pt 下不能一屏完整显示，两个“是(全部)”空筛选器保留，均记录为已知限制。未写无条件的 Desktop PASS。
分支/目录：`role/M5` / `workspaces/R5_P6/`。

## 输入与固定版本

| 输入 | 位置/版本 | 用途 |
|---|---|---|
| v0 基线 | `origin/role/M1` @ `b910c96` 的 `v0_Baseline_Inspected.pbix` | P6 页与散点图输入 |
| v0 SHA-256 | `721421d52963c9965e9343a10fd64f5e5cb25d579693ebbbca2409b613c0ec0b` | 复制时已复核一致 |
| 散点期望表 | M1 `Baseline_Summary_Exports/07_Scatter_Expected.csv` | 70 个 ≥100 笔类别 |
| 全量交易 | M1 `Baseline_Summary_Exports/TRANSACTIONS_full.csv` | 独立复算 |
| M2 英文草稿 | `origin/role/M2` @ `f525e81` 的 `P6_P7_Narratives_Draft.md` | 数字来源与初稿，176 词 |
| 最终 v1_P6 | `workspaces/R5_P6/v1_P6.pbix` | SHA-256 `7febcde6c68ce4b01867753099b26f9d5da16e28bda9d0d01413df082c6d49f7` |

## 静态解析（v0 PBIR）

- v0 为 PBIR 结构：`Report/definition/pages/*/page.json` + `visuals/*/visual.json`，没有 `Report/Layout`。
- P6 页：`displayName = Problem 6 Analysis`，1280×720，`FitToPage`。
- 散点图：`visualType = scatterChart`；Category=`TRANSACTIONS.CATEGORY`；X=`ScatterNumberTransactions`；Y=`ScatterAverageAmount`；颜色=`Scattersumamount`，渐变 `#fae99f` → `#be4a47`；气泡形状 diamond。
- 视觉筛选：`ScatterNumberTransactions` 为 `Advanced`/`ComparisonKind 2`，右值 `100L`，即 `>= 100`；最终文件仍保留。
- 页面筛选：空。文本框占位已删除，最终正文 245 words。
- 无地图视觉对象；静态检查对 v1_P6 报告 `0 map visuals across 8 page(s)`。

## 独立复算（从原始行与期望表）

- 全量：49,008 行、220 个类别；≥100 笔的类别 **70 个**。
- 重点类别：

| 类别 | 笔数 | 净额（税前） | 笔均 |
|---|---:|---:|---:|
| `EATING PLACES, RESTAURANTS` | 5,268 | $430,473.22 | $81.71 |
| `HOTELS/MOTELS/INNS/RESORT` | 2,166 | $651,478.39 | $300.77 |
| `MISCELLANEOUS PUBLISHING AND PRINTING` | 172 | $77,524.34 | $450.72 |

- 极值：笔数最多=餐厅；总额最高=住宿；笔均最高=Miscellaneous publishing and printing。三项均与 M2 草稿一致。
- 住宿笔数 2,166 < 餐厅 5,268 的一半（2,634），“fewer than half”成立。
- 口径：`SUM(AMOUNT)` 税前净额，含退款/负值；笔均=净额/笔数；散点图覆盖完整数据期（2017-03-01 至 2018-11-30），不限于 FY17-18。

## 英文稿与应用

- 终稿见 [P6_Analysis_Text_EN.md](P6_Analysis_Text_EN.md)，**245 words**（仓库 `count_english_words` 口径，≤600）。
- 结构：引言 + `Insight 1 — frequency does not imply value` + `Insight 2 — a high average can hide a small total` + 结论；每条含观察、数字证据、管理动作。
- 所有数字均可追溯到上表；未把退款写成已证实的异常。
- 已保存进 P6 右侧文本框；占位文字 `Type your analysis here:` 已删除。

## Desktop 实测记录（M5）

| 项目 | 结果 | 证据 |
|---|---|---|
| 打开 v1_P6，P6 页渲染散点图 | PASS | `截图留证.png`（13:08）；保存后的 PBIX 可解析 |
| 视觉筛选 `ScatterNumberTransactions >= 100` | PASS | 截图筛选器面板；最终 PBIX `filterConfig` |
| 页面/报表筛选为空 | PASS | 截图与 PBIX 解析均为空 |
| 导出散点数据 | PASS | `P6_Scatter_Desktop_Export.csv`，70 行 |
| 导出与期望表比对 | PASS | `compare_p6_export.py`：70/70 类，笔数/笔均/总额一致 |
| 文本框粘贴 245 词正文 | PASS | 最终 PBIX 文本解析 245 words |
| 删除占位文字 | PASS | 最终 PBIX 第一段已非占位文字 |
| 文本框一屏完整可读 | **KNOWN_LIMITATION** | 12pt 下正文不能完全显示，8pt 仍放不下且不美观；M5 决定保留 12pt |
| 关闭并重开复核 | PARTIAL | 文件已保存；Agent 无法独立复核关闭重开过程 |
| 跨机验收（M8） | NOT_RUN | 外部 |

补充说明：

- 散点图仍有两个“是(全部)”空筛选器：`CATEGORY` 和 `ScatterAverageAmount`。它们不排除任何值，不影响 70/70 比对。2026-12-03 尝试直接编辑 PBIX 删除，Desktop 无法打开，已回滚原版；清理待办关闭，保留原状。
- `截图留证.png` 拍摄于 13:08，早于 13:13 的占位符删除；截图仍能证明散点图、筛选器和文本排版状态，但页面上方占位文字以最终 PBIX 解析为准。
- 文本在 12pt 下被截断是当前唯一未满足的组内验收项；最终提交时由 M7/M8 决定是否缩短文字或调整文本框/版面。

## 检查结果汇总

| 检查 | 状态 | 说明 |
|---|---|---|
| 全量行数/类别/70 类门槛 | PASS（静态/CSV） | 49,008 / 220 / 70 |
| 三类数字与 M2 草稿一致 | PASS（静态/CSV） | 逐项复算 |
| P6 散点 X/Y/Details/颜色/筛选 | PASS（静态 PBIR） | 见上 |
| 无地图 | PASS（静态） | 0 map visuals |
| 英文稿 ≤600 词 | PASS | 245 words |
| 异构导出比对脚本 | PASS | 自测 + 真实 70 类 + UTF-16/TSV |
| Desktop 渲染/筛选/导出/比对/粘贴 | PASS | 见上 |
| 文本框一屏可读 | KNOWN_LIMITATION | 12pt 截断，M5 接受现状 |
| 关闭重开 | PARTIAL | 未独立复核 |
| 跨机（M8） | NOT_RUN | 外部 |

## 已知限制与风险

- PBIR 与旧校验脚本不兼容：已在 `scripts/verify_cw3_repo.py` 增加 PBIR 解析，并保留 legacy `Report/Layout` 行为；本地对老师原始 PBIX（legacy）与 v1_P6（PBIR）均通过。
- 本地 `git fetch` 早先失败（代理未开）；提交时已按 7890 代理尝试。
- 为让分支自带检查，已从 `origin/main` 同步 `scripts/verify_cw3_repo.py`、`.github/workflows/cw3-checks.yml`、`05_AI思考约束边界_课程对齐Prompt.md` 与 `.gitignore`；这些是共享文件，是否合入 `main` 由 M7/组长决定。
- v1_P6 的 Page 7 仍有预置 `COUNTRY='USA'` 页面筛选（D3），静态检查为 WARN；不影响 P6，但 M6/M8 需按项目计划处理。
- 两个“是(全部)”空筛选器保留原状（清理待办已关闭）；文本框截断仍待 M7/M8 决定是否调整。

## 下一步

M5 数据侧已完成；提交 `role/M5` 后由 M2 复核数字与文案、M6 复核可读性、M7 处理文本截断（空筛选器保留，清理待办已关闭）、M8 跨机验收。
