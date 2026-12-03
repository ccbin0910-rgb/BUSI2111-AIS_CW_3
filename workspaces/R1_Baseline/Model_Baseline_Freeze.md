# M1 模型基线盘点与冻结说明

状态：M1 本轮基线收尾 PASS；全组最终验收仍待 M8。D1–D3、列属性、TAX 保存重开、原第八页 USA 筛选下的实际交易计数及保存后数据一致性均已核实。M2 独立数据对账已发布且由 M1 核对采纳。M1 已采纳 M6 固定提交的两国范围决定及其 Desktop 交互证据；M1 本机因 Desktop 拒绝打开 M6 文件而未能独立重放，M7 八页候选的模型抽检和本机 D3 核心交互现已完成（见 M1_M7_Desktop_Receipt.md）；该候选的实测不能改写旧 M6 源稿的失败记录，M8 跨机验收仍待处理。详见 `M1_D3_Receipt_M6_P7.md` 和 `HANDOFF_PLAN.md`。

## 来源及范围

- 输入提交：`b067d6aa87299f3d189397d954c3977adbb13ce4`；工作分支 `role/M1`。
- 原 PBIX SHA-256：`6b228bb0060bf57709c0b79d0822f531dcb376de975273caf681e3dfb65ddc26`。
- 用户下载的 PBIX 与仓库原件字节完全一致；用户提供的 PDF 与仓库指南也完全一致（SHA-256 `0bfc16fe4e770faf2ff742c5c62c81bdc3e13c6fd7450287e8f4e73c3e7678db`）。
- 实际方法：PBIXRay 0.15.5 读取嵌入的 VertiPaq 数据和元数据；Python Decimal 对导出原始行聚合；PDF 第 3–5 页已渲染目视核对。
- `v0_Baseline_Inspected.pbix` 是经 Power BI Desktop 保存的基线副本；TAX 显示格式改为 `0.00`，Desktop 将报表存储升级为 Report/definition 结构，文件并非与原件字节相同。重新提取确认原始数据、Power Query 和三个度量值均保持一致，八个原页面保留。完整证据见 `Saved_Baseline_Verification.json`；交付 SHA-256 为 `721421d52963c9965e9343a10fd64f5e5cb25d579693ebbbca2409b613c0ec0b`。
- 老师要求：按指南完成 7 题，无需清洗数据，P6/P7 各不超过 600 词。成员一分工、冻结文档、CSV、固定分支是组内协作安排，并非额外评分要求。

## D1：实际模型

TRANSACTIONS 为 49,008 行、11 列，交易号 49,008 个且唯一；464 个员工；220 个类别。所有 11 列均未发现空值/空字符串。日期范围 2017-03-01 至 2018-11-30。

| 列 | 模型实际类型 | 默认汇总 | 格式/属性 |
|---|---|---|---|
| AMOUNT | Double | Sum | `#,0.00` |
| TAX | Double | Sum | Desktop Column tools：十进制数字，小数位 2（显示如 `0.00`）；已保存并关闭重开复核 |
| DATE | DateTime | None | 未指定 |
| CATEGORY / COUNTRY / EMPID / MERCHANT / TRANSACTION NUMBER (T#) / ZIP / CITY / STATE | Text | None | 未指定 |

EMPID、交易号、ZIP 已为不汇总（SummarizeBy=2），不需要转换为整数。元数据数值解释依据 [Microsoft Column.SummarizeBy](https://learn.microsoft.com/en-us/dotnet/api/microsoft.analysisservices.tabular.column.summarizeby) 和 [DataType](https://learn.microsoft.com/en-us/dotnet/api/microsoft.analysisservices.tabular.datatype)。完整属性见 `08_Transaction_Column_Metadata.csv`。EMPID、交易号、ZIP 与 TAX 的 Power BI Desktop Column tools 复核截图见 `Evidence/06_EMPId_ColumnTools.png` 至 `Evidence/10_TAX_2dp_Reopened.png`。

三个已有度量值原文：

```dax
ScatterAverageAmount = AVERAGE(TRANSACTIONS[AMOUNT])
ScatterNumberTransactions = count(TRANSACTIONS[TRANSACTION NUMBER (T#)])
Scattersumamount = sum(TRANSACTIONS[AMOUNT])
```

本次提取只发现上述 3 个显式度量值；TRANSACTIONS 的 11 列均非隐藏列、无计算列。桌面 DAX 查询 `INFO.VIEW.MEASURES()` 确认只有这三个显式度量值。另有 DateTableTemplate 和 LocalDateTable 两个系统日期表及其计算列。仓库原来的“只有单表”应理解为一个业务表，而不是整个模型只有一张物理表。

**查询来源修正**：ZIP 中没有独立 DataMashup，不代表模型没有 Power Query。分区内保留了 Excel 来源、Promoted Headers、Changed Type 三步 M 查询，且引用原作者电脑上的 PCARDDATASET.xlsx。当前缓存足以离线分析；不要为核对本作业点击刷新或改写来源路径。M 中 EMPID/交易号曾转换为整数，但模型当前属性为 Text，交接时应以当前模型为准。

## D2：金额口径

| 指标 | 实际提取数据复算 |
|---|---:|
| COUNTROWS | 49,008 |
| SUM(AMOUNT) | 6,876,303.63 |
| SUM(TAX) | 30,284.84 |
| SUM(AMOUNT+TAX) | 6,906,588.47 |
| 平均 AMOUNT（两位小数） | 140.31 |
| 不重复 EMPID | 464 |

指南 p.4 的总额及平均值对应 **AMOUNT 税前金额**。推荐 P1/P2/P3/P5 统一使用 SUM(AMOUNT)，保留负值。已有 Scatter 公式也使用 AMOUNT。Desktop 查询证据见 `Evidence/01_Desktop_KPI.png`；M2 固定提交 `f525e815ac090e09356561952ca2df3a45f93547` 已独立复算，M1 核对输入哈希并复跑其脚本，七组对账均无差异，见 `M2_Receipt_Verification.json`。

## D3：类别及国家

航空条件必须用 `CATEGORY = "AIRLINES" AND AMOUNT < 0`。不要用包含 AIRLINE 的模糊匹配，因为还存在 `AIR CARRIERS, AIRLINES-NOT ELSEWHERE CLASSIFIED`，模糊匹配会额外包含 EMPID 22（5 笔），偏离示例。

精确条件下至少 3 次退货员工：348（20 次）、362（6 次）、198（3 次）。198 的交易号为 9124、33878、33879，金额合计 -4,117.21，与指南 p.5 一致。

| COUNTRY 实际值 | 笔数 | AMOUNT 合计 |
|---|---:|---:|
| USA | 47,791 | 6,626,319.15 |
| INT | 1,217 | 249,984.48 |

不存在 `US` 值。原第 8 个页面（索引 7）`Problem 7 (if needed)` 的 COUNTRY='USA' 条件**不是空筛选**，源数据中该筛选会保留 47,791 笔并排除全部 INT。桌面界面将其显示在 Drill-through（钻取）区域，且“保留所有筛选器”开启；它不是普通页面筛选卡片。基线保留原设置；M6 应在自己的副本中判断其对钻取目标页的影响，并验证全公司分析是否要移除或显式标明美国范围。由 M6 记录最终处置。

## 导出数据与质量

`Baseline_Summary_Exports/` 内：01 总览；02/02b 类别汇总；03 国家；04/04b/04c/04d 航空退货明细、全员工计数、合格员工及示例；05/05b 财年全员工/超限；06 空值检查；07 散点预期；08 模型属性。另附完整 TRANSACTIONS_full.csv 供 M2 从原始行独立复算。

- 898 笔负 AMOUNT、2 笔零 AMOUNT、55 笔负 TAX；保留全部记录，不将负数自动判断为错误或舞弊。
- FY17-18 为 `2017-07-01 <= DATE < 2018-07-01`；10 人超过 50,000。完整清单见 05b，不用全表 21 个月替代该财年。
- 散点预期 70 个类别满足至少 100 笔。源图筛选条件保留；实际图表运行仍待检查。
- 类别与国家两套汇总各自回加到 49,008 和 6,876,303.63；9 项自动数据校验通过，详见 Data_Verification.json。
- Power BI Desktop DAX 查询成功显示 49,008、6,876,303.63、30,284.84、6,906,588.47、140.31、464；国家分布 47,791/1,217；航空退货员工及笔数 198/3、362/6、348/20。查询截图及列属性截图存于 `Evidence/`。
- CSV 为 UTF-8 BOM。导入 Excel 时将 EMPID、交易号、ZIP 明确设为文本，避免自动转换。

## 桌面验收清单（未执行项目不得勾为 PASS）

1. 已打开副本，八页标签见 Evidence/13，不刷新数据源。此次未单独归档 Desktop 版本画面；M8 应在独立打开回执中记录其实际版本。
2. Desktop DAX 查询已执行并截图，核对 49,008、6,876,303.63、30,284.84、464、47,791、1,217；见 Evidence/01–04 和 Desktop_Validation.dax。
3. 已在 Power BI Desktop Column tools 复核 EMPID、TRANSACTION NUMBER (T#)、ZIP 与 TAX；TAX 为 Decimal number、小数位 2，保存交付 PBIX、关闭并重新打开后仍为两位小数（`Evidence/10_TAX_2dp_Reopened.png`）。模型元数据/Scatter 公式/系统日期表检查见上文。
4. 已在原索引 7 页面确认 COUNTRY=USA 位于 Drill-through 区域；普通页面/全报表筛选区为空。该页临时表格使用现有 `ScatterNumberTransactions`，实际显示 47,791。证据为 `Evidence/11_Page8_USA_Drillthrough.png`、`12_Page8_USA_47791_TemporaryVisual.png`。测试后两次撤销，临时视觉对象已消失，见 `13_Page8_Restored_8Pages.png`，随后关闭 Desktop。此项验证当前目标页筛选结果，不代表已测试未来 M6 的所有跨页钻取路径。
5. 已重新读取关闭后的磁盘 PBIX：49,008×11 全部单元格与原件逐项相同，三个 Scatter DAX 和 Power Query 相同；8 个原页面、4 个原视觉对象、无地图、无临时验证表。P6 的 >=100 门槛保留在报表定义；其实际交互及最终分析由 M5 验收。执行方法见 `verify_saved_baseline.py`，结果见 `Saved_Baseline_Verification.json`。保存后的列属性另存 `Baseline_Summary_Exports/09_Saved_Column_Metadata.csv`，原 08 文件为最初提取快照。
6. M2 数据复算已完成并采纳；M8 独立跨机打开仍 NOT_RUN。M6 范围决定已采纳；M7 候选模型和本机 D3 核心路径已复核。详见 `HANDOFF_PLAN.md`。

本地 CSV checkout 可能因 Git 的 CRLF 转换与 Git blob 字节不同。M2 对账所用固定提交 94081a5 的原始 CSV blob SHA-256 为 `d8e6becdb9e66578f4493b6d19cc53b3e4619434289207fcc4bddbe50872ca56`；本次按该 blob 原字节重跑 M2 脚本，未用换行不同的本地文件冒充相同哈希。

## 口头自检

- 为什么不加税？AMOUNT 是税前，且其汇总精确复现老师示例；加税会多出 30,284.84。
- 为什么航空不能模糊匹配？其他包含 AIRLINES 的类别会把不属于示例范围的员工计入。
- 为什么不删除负值？负值是退款，P4 专门分析这些交易；删掉会破坏总额及业务含义。
