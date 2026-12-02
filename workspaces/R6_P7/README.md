# 成员六交付回执 · Problem 7 采购卡支出分析

打开 [v1_P7.pbix](v1_P7.pbix) 后，先看采购卡支出的地理分布，再切到 **Problem 7 Spending drivers** 解释财年末的净支出降幅。两页均使用课程原有的 1280 × 720 画布，左侧从上往下读图，右侧原生文本框写入英文发现。[第一页实图](Evidence/27_Exposure.jpg) · [第二页实图](Evidence/32_Spending_Drivers.jpg) · [分角色交接](M6_Handoff_Plan.md)

## 第一页 · 哪些采购值得优先抽查？

| 在报表中如何查看 | 看到了什么 | 如何用于复核 |
| --- | --- | --- |
| 对照净支出占比圆环和右下国家表。在圆环点 INT，再点 USA，观察类别表和财年趋势。 | 国际交易占全期笔数 2.48%、净支出 3.64%，笔均 $205.41。美国笔均 $138.65。国际未分类住宿有 146 笔、$68,404.67，占国际净额 27.36%。 | 审阅差旅审批时先在同类商户内比较笔均，以免把类别构成差异归因于国家。[国际](Evidence/28_INT_Donut.jpg) · [美国](Evidence/29_USA_Donut.jpg) |
| 对照按笔数和按净额排列的州图。点 IL 或 TX，查看右边的“州＋城市”明细。 | IL 占全美笔数 51.84%、净额 38.24%。East Peoria 的 5,748 笔低于 Peoria 的 6,553 笔，净额却更高（$619,422.05 对 $420,521.32）。TX 的笔数第五、净额第二。 | 高频地点适合抽查日常处理，高金额地点适合抽查审批。两种抽样目标会选出不同地点。[IL](Evidence/30_IL_Cities.jpg) · [TX](Evidence/31_TX_Cities.jpg) |
| 在两国默认视图查看 2017 年 7 月至 2018 年 6 月折线。 | 四月净支出达财年峰值 $407,623.65，2,656 笔。六月为 $260,943.34，2,057 笔。 | 转到第二页，判断降幅来自哪些类别，再对相应凭证抽查。[月度数据](Evidence/FY_monthly.csv) |

全期覆盖 2017 年 3 月至 2018 年 11 月的 49,008 个唯一交易号。支出取银行入账日和带符号的税前金额。州与城市指商户所在地，城市份额始终以全美 47,791 笔及 $6,626,319.15 为分母。国家表与圆环都可控制类别表和财年折线。[国家](Evidence/Country_scope.csv) · [商户类别](Evidence/Category_detail.csv) · [州](Evidence/US_States.csv) · [城市](Evidence/US_Cities.csv)

## 第二页 · 净支出减少了多少，谁抵消了降幅？

1. **先读三张金额卡，再沿瀑布图从四月走到六月。** 82 类合计减少 $233,202.27，73 类合计增加 $86,521.96，增加额抵消了减少额的 37.10%。两者相加得到净变化 −$146,680.31，比四月低 35.98%。瀑布单列绝对变动最大的五类，其余 150 类合计 −$23,051.36。图上金额取整，类别表、下方收支表及金额卡保留到分。[金额勾稽](Evidence/Movement_Totals.csv) · [其余 150 类的两月收支](Evidence/37_Other_Categories.jpg)
2. **按 Change USD 查看全部 155 类，再反向排序。** 七列包括原商户类别、四月和六月净额、六月减四月的差额、占公司净降幅的比重，以及两个月各自的笔数。航空、酒店和餐馆共减少 $138,388.40，占净降幅 94.35%，占全部减少额 59.34%。差别来自其他类别的增长。助听器商户增长最多，$843.00 增至 $8,289.07，其净降幅贡献显示 −5.08%。仅在一个月有入账的类别也计入表内，差额按另一月零入账计算。[完整类别表](Evidence/Category_Bridge.csv) · [反向排序](Evidence/34_Offsets_Sorted.jpg) · [助听器商户明细](Evidence/35_Hearing_Aid_Postings.jpg)
3. **点 Airlines，区分正额减少和贷记增加。** 航空正额从 $97,415.42 减为 $9,526.13，解释航空自身降幅的 87.06%。六月另有两笔贷记，合计 −$13,067.12，使六月航空净额为 −$3,540.99。按交易号 36198 和 36908 核对原机票和贷记，再判断可归因于采购节约的金额。[航空联动](Evidence/33_Airline_Waterfall.jpg) · [两笔交易](Evidence/June_Airline_Credits.csv) · [正负入账导出](Evidence/Posting_Drivers.csv)

瀑布图和类别表均可筛选最下方的收支表。点某一类别可同时看两个月；点六月合计可单看六月 2,057 笔。三个金额卡和完整类别表始终保留两月公司基准。再次点同一数据点可取消选择。右栏注明了基准范围。[六月端点](Evidence/36_June_Endpoint.jpg)

## 课程模板、数据模型与验收

- 原主 P7 页和备用 P7 页分别承载总览与支出驱动，两个官方右栏文本框均保留原位置、尺寸和容器。两页分别有 7 个和 6 个原生数据视觉，零地图。右栏分别为 149、160 个英文词。按仓库计数器，含两个页眉全文共 **333 词**，课程上限为 600。P1–P6 页面与 Moodle 原件逐项比对一致。[作业指南第 3、6 页](<../../Assignment_3/Group Project Assignment 3 - MS POWER BI.pdf>) · [评分表](<../../Assignment_3/Grading Rubrics Assignment 3 - MS POWER BI.pdf>) · [课堂交叉校验](<../../Assessment 3 Lab Seminar交叉校验报告.docx>)
- 本版在 TRANSACTIONS 内增加六个 P7 度量值及一个隐藏显示列。瀑布图将五个长类别名缩短，完整类别表仍显示原始分类。220 个原始类别与显示标签一一对应。两个模型的三张表、原始字段、三个 Scatter 度量值、三个分区和一个关系逐项复核。与上版 PBIX 比较，差异位于 DataModel 和 Report/Layout。M7 集成时须同时迁移七个新增定义。[度量值与显示列](P7_Spend_Movement_Measures.dax) · [模型核对记录](Evidence/P7_Model_Audit.json)
- M6 在 Windows Power BI Desktop 2.160.1151.0 x64 重新打开成品等哈希副本，实测两页及上述选择、排序、收支联动。重跑九份 DAX 导出，对账七份分组表共 2,971 组、两笔航空贷记和一行公司变化控制数。再将重开模型的 49,008 笔、11 个原始字段与 M1 的固定 CSV 逐笔比对，并核验 M2 工作簿的两国和 21 个入账月份。其余成员的独立回执和集成后跨机验收见交接计划。[九段 DAX](P7_Verification.dax) · [复核脚本](verify_p7.py) · [D3 回执](M1_D3_Receipt.md) · [本轮 SQL](../../handoff_logs/entries/20261202_1006_M6_spend_movement.sql)
- 证据 27–37 对应本版。先前的单页文件及当时的证据可按固定提交回看。[单页版本](<https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/6382393e2cae54031c8b1864325d64699d975bed/workspaces/R6_P7/README.md>)

## 固定输入与复核命令

| 文件 | SHA-256 |
| --- | --- |
| [M1 冻结基线](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/b910c966ace096a7b970737e1e0260100275e9d3/workspaces/R1_Baseline/v0_Baseline_Inspected.pbix) | `721421d52963c9965e9343a10fd64f5e5cb25d579693ebbbca2409b613c0ec0b` |
| [M1 完整交易 CSV](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/b910c966ace096a7b970737e1e0260100275e9d3/workspaces/R1_Baseline/Baseline_Summary_Exports/TRANSACTIONS_full.csv) | `d8e6becdb9e66578f4493b6d19cc53b3e4619434289207fcc4bddbe50872ca56` |
| [M2 口径](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/f525e815ac090e09356561952ca2df3a45f93547/workspaces/R2_Reconciliation/KPI_Calculation_Spec.md) | `001243df7c771b4a28915cdcf9da4704aef40ac5dcd7444b23a37fd8c559794d` |
| [M2 工作簿](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/f525e815ac090e09356561952ca2df3a45f93547/workspaces/R2_Reconciliation/Reconciliation_Workbook.xlsx) | `f14a21cedebfb9cf0f1700f5f404d8b706873e952ebd96f042545e80fd962272` |
| [M2 英文稿](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/f525e815ac090e09356561952ca2df3a45f93547/workspaces/R2_Reconciliation/P6_P7_Narratives_Draft.md) | `8ac38c2f97007dc80371879bce6a29a95a81fabfe5a4db921e5cc7055686f291` |
| [本次 M6 双页成品](v1_P7.pbix) | **`6e197e5bbf1b2fffb7a2991c53c17dcb2a6f60704ef8cc30c289b8e79bcc1885`** |

在仓库根目录运行以下命令。第一条会从 M1 的固定 Git 提交读取交易。需要复核 M2 时，可在该命令末尾加 `--m2-workbook "工作簿路径"`（需 openpyxl）。如从 Desktop 重新导出全部交易，保留 M1 原列名、日期采用 ISO 格式，并加入 `P7 category label`，再用 `--desktop-facts "本地导出路径"` 逐笔比较。

```text
python -X utf8 workspaces/R6_P7/verify_p7.py
python -X utf8 handoff_logs/query_logs.py --check --summary
python -X utf8 scripts/verify_cw3_repo.py --pbix workspaces/R6_P7/v1_P7.pbix
```
