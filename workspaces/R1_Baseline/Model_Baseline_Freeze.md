# M1 模型基线盘点与冻结说明

状态：PARTIAL。二进制提取、Decimal 独立复算、Power BI Desktop DAX 查询、所需列属性截图，以及 TAX 两位小数格式保存后关闭重开复核均已完成。页面筛选/交互的桌面实测及 M2/M8 独立签收仍未完成。文件名中的 Inspected 不代表完整交接验收通过。

## 来源及范围

- 输入提交：`b067d6aa87299f3d189397d954c3977adbb13ce4`；工作分支 `role/M1`。
- 原 PBIX SHA-256：`6b228bb0060bf57709c0b79d0822f531dcb376de975273caf681e3dfb65ddc26`。
- 用户下载的 PBIX 与仓库原件字节完全一致；用户提供的 PDF 与仓库指南也完全一致（SHA-256 `0bfc16fe4e770faf2ff742c5c62c81bdc3e13c6fd7450287e8f4e73c3e7678db`）。
- 实际方法：PBIXRay 0.15.5 读取嵌入的 VertiPaq 数据和元数据；Python Decimal 对导出原始行聚合；PDF 第 3–5 页已渲染目视核对。
- `v0_Baseline_Inspected.pbix` 目前为原件的无损副本，未改数据、查询、度量值、筛选器及页面。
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

指南 p.4 的总额及平均值对应 **AMOUNT 税前金额**。推荐 P1/P2/P3/P5 统一使用 SUM(AMOUNT)，保留负值。已有 Scatter 公式也使用 AMOUNT。此结论已有数据证据；按组内 SOP，仍需桌面查询截图及 M2 独立复核后正式签收。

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

1. 打开副本，截图记录应用版本及 8 页标签；不刷新数据源。
2. 在 DAX 查询视图运行 Desktop_Validation.dax；将结果截图保存到 Evidence/，核对 49,008、6,876,303.63、30,284.84、464、47,791、1,217。
3. 已在 Power BI Desktop Column tools 复核 EMPID、TRANSACTION NUMBER (T#)、ZIP 与 TAX；TAX 为 Decimal number、小数位 2，保存交付 PBIX、关闭并重新打开后仍为两位小数（`Evidence/10_TAX_2dp_Reopened.png`）。模型元数据/Scatter 公式/系统日期表检查见上文。
4. 在原索引 7 页面检查 USA 页面筛选器；用同条件查询验证笔数。不要把 DAX 查询的上下文当作已验证页面交互。
5. 检查 8 页、无地图、P6 scatter >=100；无临时测试页。关闭文件后重新提取，确认原始 49,008 行及 3 个 Scatter 公式未变化。
6. M2 独立复算，M8 独立打开并签收。当前二者均 NOT_RUN。

## 口头自检

- 为什么不加税？AMOUNT 是税前，且其汇总精确复现老师示例；加税会多出 30,284.84。
- 为什么航空不能模糊匹配？其他包含 AIRLINES 的类别会把不属于示例范围的员工计入。
- 为什么不删除负值？负值是退款，P4 专门分析这些交易；删掉会破坏总额及业务含义。
