# 成员六交付回执 · Problem 7 采购卡支出分析

打开 [v1_P7.pbix](v1_P7.pbix)，文件会进入官方的 **Problem 7 Your own dashboard**。四页内容已合入一张 1280 × 720 报表页。左侧从上到下是国家和商户类别、美国州与城市、财年趋势与类别降幅，以及四月和六月的正额与贷记明细。右侧沿用课程原件的分析文本框，内含三段英文发现和相应的采购卡复核建议。[单页实图](Evidence/20_Single_Page.jpg) · [交接计划](M6_Handoff_Plan.md)

## 如何复现右栏的三项发现

| 问题 | 单页操作 | 图中读数与管理含义 |
| --- | --- | --- |
| 国际交易的笔均为何值得单独检查？ | 在左上国家表依次点 INT、USA，查看右侧类别表的笔数、金额、笔均及金额占比。国家选择也会更新财年折线。再次点同一行可恢复全部。 | INT 为 1,217 笔，笔均 $205.41。USA 为 47,791 笔，笔均 $138.65。INT 的未分类住宿有 146 笔、$68,404.67，占国际净额 27.36%。制定差旅政策前，应先在相同商户类别内比较笔均。[INT](Evidence/21_Single_INT.jpg) · [USA](Evidence/22_Single_USA.jpg) |
| 按交易量和按金额抽样，会选到相同地点吗？ | 对照两个州排名，点笔数图的 IL，再点净额图的 TX，查看城市表。城市按州和城市名联合识别，两项百分比始终使用全美分母。 | IL 占美国笔数 51.84%、净额 38.24%。在 IL，Peoria 有 6,553 笔、$420,521.32，East Peoria 有 5,748 笔、$619,422.05。TX 的笔数排名第五，净额排名第二。流程抽查宜覆盖高频地点，审批抽查还需覆盖高金额地点。[IL](Evidence/23_Single_IL.jpg) · [TX](Evidence/24_Single_TX.jpg) |
| 四月到六月的支出减少有多少来自航空？ | 清除选择，沿完整财年的折线找到四月峰值，再读相邻的三类商户比较表。点 AIRLINES，底表同时显示两个月的正额、贷记与净额。 | 全公司四月净支出 $407,623.65，六月 $260,943.34，降幅 35.98%。航空净额从 $97,415.42 变为 −$3,540.99，占公司 $146,680.31 减少额的 68.83%。六月 40 笔正额 $9,526.13 与 2 笔贷记 −$13,067.12 勾稽至该净额。核对机票原凭证后再判断节约原因。[航空联动](Evidence/25_Single_Airlines.jpg) · [两笔贷记明细](Evidence/June_Airline_Credits.csv) |

右栏展示有明确数值范围的基准读数。国家选择作用于商户类别和财年折线，美国州的选择作用于城市明细。也可以从页首的商户类别表选择类别，再到底表核对两个月的正额和贷记。例如酒店类四月 149 笔、净额 $39,825.73，六月 57 笔、净额 $15,659.53。[酒店跨区联动](Evidence/26_Single_Hotels.jpg)

## 数据范围与解释

- 全期包含 2017 年 3 月至 2018 年 11 月的 49,008 个唯一交易号。每个交易号计一笔，税前美元净额按带符号的 AMOUNT 汇总。财年折线按银行入账日取 2017 年 7 月至 2018 年 6 月，合计 27,919 笔、$3,913,419.22。基准视图覆盖两国。[国家对账](Evidence/Country_scope.csv) · [分国家财月](Evidence/FY_monthly.csv)
- 美国州和城市以商户所在地分组，覆盖 50 州及 DC。城市笔数和净额百分比的全美分母分别为 47,791 笔和 $6,626,319.15。相同城市名可跨州出现，例如 IL 的 Peoria 有 6,553 笔，AZ 的 Peoria 有 1 笔。实际出行地点需查行程记录。[州](Evidence/US_States.csv) · [州和城市](Evidence/US_Cities.csv)
- 中部比较表显示四月、六月任一月有入账的 155 个类别中，四月净额减六月净额最大的三个类别。航空、酒店和餐馆分别减少 $100,956.41、$24,166.20 和 $13,265.79。全部类别保留正负贡献，合计为全公司的净减少额。底表的空白贷记格表示所选范围没有负额入账。[类别差额](Evidence/Category_Bridge.csv) · [类别收支明细](Evidence/Posting_Drivers.csv)
- P4 的独立问题按员工筛查全期至少三笔航空退货。P7 按两个入账月份解释公司净额变化，可用交易号 36198 和 36908 追踪两笔六月航空贷记。原数据支持核对记账金额，退票原因需查票据。[M4 的固定口径](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/88a3136954d0280e1cebde60aec61b5b985acff0/workspaces/R4_P4_P5/P4_P5_Measures.dax) · [原交易定位](Evidence/June_Airline_Credits.csv)

## 模板与实测

官方主 P7 页的名称、内部标识、画布和右侧文本框位置、尺寸及原生对象均已逐项对照。左侧有五张数据表、两张横条图和一张折线图，所有数据视觉均可在 Power BI 中编辑。右栏含小标题在内为 **168 词**，按仓库计数器连同左侧页眉合计 **182 词**，课程上限为 600 词。文件共 7 页，零地图。Problems 1–6 的页面定义逐项等于课程原件。[作业指南第 3、6 页](<../../Assignment_3/Group Project Assignment 3 - MS POWER BI.pdf>) · [课程评分表](<../../Assignment_3/Grading Rubrics Assignment 3 - MS POWER BI.pdf>) · [Lab Seminar 交叉校验报告](<../../Assessment 3 Lab Seminar交叉校验报告.docx>)

本机用 Windows Power BI Desktop 2.160.1151.0 x64 打开交付文件的等哈希副本。截图 20–26 对应本版，从默认视图分别验证两个国家、两个州、航空及酒店，再清除选择复核全期和两个月基准。对该副本的本地 Analysis Services 引擎重跑全部八段 DAX，八份 CSV 与下列存档逐字节一致。七份汇总共 2,971 组，另有两笔交易逐行勾稽。成员二固定工作簿的两国与全部 21 个月的笔数、净额、笔均及两国净额占比已独立对账。[DAX](P7_Verification.dax) · [复算脚本](verify_p7.py) · [类别明细](Evidence/Category_detail.csv) · [D3 回执](M1_D3_Receipt.md)

M6 本机范围通过。M1 登记 D3，M2 独立核数及审阅英文，M5 复点，M7 集成及 M8 第二台 Windows 测试的状态见交接计划。截图 01–19 与四页操作方式属于前版，可按固定提交回看。[四页版及当时回执](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/c92f26d5dedc5c9cb3526c13b1dd969af86ff56e/workspaces/R6_P7/README.md)

## 固定输入与复核命令

| 文件 | SHA-256 |
| --- | --- |
| [M1 冻结基线](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/b910c966ace096a7b970737e1e0260100275e9d3/workspaces/R1_Baseline/v0_Baseline_Inspected.pbix) | `721421d52963c9965e9343a10fd64f5e5cb25d579693ebbbca2409b613c0ec0b` |
| [M1 完整交易 CSV](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/b910c966ace096a7b970737e1e0260100275e9d3/workspaces/R1_Baseline/Baseline_Summary_Exports/TRANSACTIONS_full.csv) | `d8e6becdb9e66578f4493b6d19cc53b3e4619434289207fcc4bddbe50872ca56` |
| [M2 口径](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/f525e815ac090e09356561952ca2df3a45f93547/workspaces/R2_Reconciliation/KPI_Calculation_Spec.md) | `001243df7c771b4a28915cdcf9da4704aef40ac5dcd7444b23a37fd8c559794d` |
| [M2 核对工作簿](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/f525e815ac090e09356561952ca2df3a45f93547/workspaces/R2_Reconciliation/Reconciliation_Workbook.xlsx) | `f14a21cedebfb9cf0f1700f5f404d8b706873e952ebd96f042545e80fd962272` |
| [M2 英文稿](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/f525e815ac090e09356561952ca2df3a45f93547/workspaces/R2_Reconciliation/P6_P7_Narratives_Draft.md) | `8ac38c2f97007dc80371879bce6a29a95a81fabfe5a4db921e5cc7055686f291` |
| [本次 M6 单页 PBIX](v1_P7.pbix) | **`68333095ac433ef9c1684ef583784934faa81915f1ffba9712bdf974fa7aa627`** |

与前版 PBIX 解包比较，仅 Report/Layout 的内容发生变化。嵌入 DataModel 的 SHA-256 为 `af829ddc7bd5f4866cff06e78529d9604c9cdf51f789632c12cacba64be9db04`。在仓库根目录运行以下命令。使用已安装 openpyxl 的 Python 时，可在第一行追加 `--m2-workbook "下载的工作簿路径"` 对照 M2 的 23 行。[本轮 SQL](../../handoff_logs/entries/20261201_2325_M6_official_single_page.sql)

```text
python -X utf8 workspaces/R6_P7/verify_p7.py
python -X utf8 handoff_logs/query_logs.py --check --summary
python -X utf8 scripts/verify_cw3_repo.py --pbix workspaces/R6_P7/v1_P7.pbix
```
