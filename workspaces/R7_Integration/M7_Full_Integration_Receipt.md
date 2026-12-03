# M7 八页集成回执

2026-12-03，北京时间。`role/M7` 八页候选稿供 M8 独立验收和 M1 底层抽检。M7 成员已确认发布本批候选稿、回执、证据和 SQL 日志。

[八页候选 PBIX](GroupNo_dataanalytics_Candidate.pbix) 的 SHA-256 为 `a63a81c4b2da17bb882c3fee14e975390bea5ecbff17705aad35767dc9968eab`。候选暂用 `GroupNo`，正式组号待 D4 确认。

## 固定输入与集成记录

| 来源 | 文件与 SHA-256 |
| --- | --- |
| M1 基线 [固定提交](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/commit/b910c966ace096a7b970737e1e0260100275e9d3) | `v0_Baseline_Inspected.pbix` · `721421d52963c9965e9343a10fd64f5e5cb25d579693ebbbca2409b613c0ec0b` |
| M7 已交 P1–P3 [固定提交](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/commit/f3789d21a3a515e7fdb78e7f12f1f62951955bb3) | `v1_M7_P1_P3_Integrated_Candidate.pbix` · `55d5bcf8456a2c2ec46ddee2c82768e1a9342d464e4eda76d88fea67d62b5397` |
| M2 对账 [固定工作簿](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/f525e815ac090e09356561952ca2df3a45f93547/workspaces/R2_Reconciliation/Reconciliation_Workbook.xlsx) | `Reconciliation_Workbook.xlsx` · `f14a21cedebfb9cf0f1700f5f404d8b706873e952ebd96f042545e80fd962272` |
| M4 P4–P5 [固定提交](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/commit/88a3136954d0280e1cebde60aec61b5b985acff0) | `v1_P4_P5.pbix` · `5656da3b2360547455f019379b19edd21ea4f0d071b231e7840700b6041d2a44` |
| M5 P6 [固定提交](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/commit/da28006a1b8b0e898772ca74ebbc4eb2b7cd6a70) | `v1_P6.pbix` · `7febcde6c68ce4b01867753099b26f9d5da16e28bda9d0d01413df082c6d49f7` |
| M6 P7 [固定提交](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/commit/c8b2b85647db8580573b1b7789fba8396110f2eb) | `v1_P7.pbix` · `493110decf5310d9d5a211ce5bd38e467a43d31ef4dc597c94a371fc0076f468` |

按 M8 清单逐项核对哈希，保留 `local_inputs/` 中的原件副本与集成前备份。用 Windows Power BI Desktop 2.160.1151.0 把 M6 的两页及模型保存为 Power BI 项目，在项目中合入 P1–P6 页面定义和相应度量，再用 Desktop 保存为可单独打开的 PBIX。P6 保留原文及 12 pt，将文本框从约 290 px 展宽至 436 px，同时清除两个无实际条件的筛选项。P7 双向按钮沿用 M6 原页标识，保留隐藏显示列与原有交互设定。[M8 清单](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/891a9b20596555a10ada5fedf6dedf75c5440eea/workspaces/R8_UAT/M8_阻塞催办清单_待各成员完成项.md#2-催办-m7windows-单文件集成者--最大卡点) · [M6 交接计划](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/c8b2b85647db8580573b1b7789fba8396110f2eb/workspaces/R6_P7/M6_Handoff_Plan.md#m7)

## 逐页复验

| 页面 | M7 实测与对账 | 本机截图 |
| --- | --- | --- |
| P1 | 保存后的候选重开默认页。四张卡和本机模型为 49,008 笔、$6,876,303.63、笔均 $140.31、464 位持卡人。 | [四张卡](Evidence/Full/P1_Reopened.jpg) |
| P2 | 桌面金额降序，首行酒店 $651,478.39。新候选的模型查询分别对 220 类核对笔数、净额和笔均，均与 M2 工作簿一致。 | [金额排序](Evidence/Full/P2_Reopened.jpg) |
| P3 | 桌面笔数降序，首行餐厅 5,268 笔。与 P2 共用全量类别复算。 | [笔数排序](Evidence/Full/P3_Reopened.jpg) |
| P4 | 左表为 348（20）、362（6）、198（3），右表共 29 笔。点击 198 后只返回 9124、33878、33879。取消选择恢复 29 笔。 | [全部](Evidence/Full/P4_All.jpg) · [198 联动](Evidence/Full/P4_Employee_198.jpg) |
| P5 | 2017-07-01 至 2018-06-30，限额 $50,000。屏幕显示 10 名超限员工，顺序及两列金额逐项匹配 M2，第一位 190 净支出 $190,484.79、超支 $140,484.79。 | [超支表](Evidence/Full/P5_Overspend.jpg) |
| P6 | 只有 `ScatterNumberTransactions >= 100` 为有效筛选。模型返回 70 类，笔数、净额与笔均逐类匹配 M2；桌面同屏显示完整 245 词与两条量化发现。 | [散点图和全文](Evidence/Full/P6_Analysis.jpg) |
| P7 Dashboard 1 | 全公司全期 10.39%，选择 INT 后 20.61%，INT 四月 83.36%。追查 15923 的 $13,000、EURAIL 五笔 $17,217、四月航空 30675 和 31742。点 IL 只筛城市表，国际四月指标保持 83.36%。 | [默认](Evidence/Full/P7_Dashboard1_Default.jpg) · [15923](Evidence/Full/P7_United_Trace.jpg) · [INT](Evidence/Full/P7_International.jpg) · [EURAIL](Evidence/Full/P7_Eurail_Trace.jpg) · [四月航空](Evidence/Full/P7_INT_April_Airlines.jpg) · [IL](Evidence/Full/P7_Illinois_Cities.jpg) |
| P7 Dashboard 2 | 实测页内按钮双向跳转。由首页 INT 四月进入后，第二页仍计算两国全公司净变动 −$146,680.31，返回仍保留国家和日期。点航空查看六月 40 笔正额及 2 笔贷记，贷记 −$13,067.12，净额 −$3,540.99。本机模型复算前三项下降额占净降额 94.35%、占各项下降额合计 59.34%。 | [公司比较](Evidence/Full/P7_Dashboard2_Company.jpg) · [航空贷记](Evidence/Full/P7_Dashboard2_Airline_Credits.jpg) · [返回范围](Evidence/Full/P7_INT_April_Return.jpg) |

模型与文件检查通过 20 项。49,008 行 × 11 个原始字段的值和类型逐项保持一致，集成模型另含隐藏列 `P7 category label`。三个原 `Scatter*`、四个 P1–P3、四个 P4–P5 和九个 P7 度量的公式与来源逐项相符，度量名称无冲突。`EMPID`、`T#`、`ZIP` 为不汇总，`TAX` 显示两位小数。八页零地图、零模板占位符。P7 第二页无报表或页面级 USA 限制和旧钻取绑定，两页分析合计 333 词。本机引擎执行了 M6 的全部 12 段 DAX。另打开哈希相同的独立副本，默认落在 P1，首次进入 P7 Dashboard 1 为两国全期 10.39%。截图裁到报表画布，移除画布外的桌面叠加层。[机器核验结果](Evidence/Full/Verification.json)

## 待回执与下游动作

- M8 取得固定提交和候选哈希后，用另一台 Windows 执行 U01–U12，优先确认可打开、两页右栏在其缩放可读、P7 双向导航及跨页筛选。M1 已采纳两国范围设计，先前在其设备打开 M6 源稿曾报文件或版本无法识别。请记录 Desktop 版本，并用本批候选复测及抽检底层模型。[M1 D3 回执](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/79d54ae3922b905f6f424e41594546dc7bfda728/workspaces/R1_Baseline/M1_D3_Receipt_M6_P7.md) · [M6 联审记录](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/764b0e967ddaacc7bdec329ad0295cf66dff3927/workspaces/R6_P7/P7_Joint_Review_Closeout.md)
- `role/M2` 最新核对为 `953cfbd`，P4–P7 的独立复核及英文定稿仍待补齐。全组仍须确认 D4 正式组号、Moodle 提交项和最终文件名。[M2 当前提交](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/commit/953cfbdc7cebc5afe103d91eb428672c1fe477a1)
- 全仓检查另外报告两项基线已有问题，分别为课程对齐文件中的 8 个本机 D 盘链接和 Antigravity 归档忽略规则缺项。单查本批 PBIX 的静态检查全通过。跨机复验和候选图表菜单逐表重新导出留待 M8。当前日志状态为 `PARTIAL`。[固定检查器](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/d95d82ca4917ce37e441d7decb133b185d67a0ca/scripts/verify_cw3_repo.py)
