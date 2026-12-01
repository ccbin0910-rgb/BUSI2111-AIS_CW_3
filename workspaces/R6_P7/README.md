# 成员六交付回执 · Problem 7 采购卡支出分析

打开同目录的 Power BI 文件，起始页为采购卡总览。四个 P7 页签分别回答财年末是否出现支出高点、国际交易的类别构成、美国抽样应覆盖哪些商户地点，以及哪些类别与贷记解释了财年末支出的变化。四页共 416 个英文文本框词，数据、图表和说明均嵌入同一份 PBIX。成员六本机验证已完成，组内独立复核待回传。[下载 v1_P7.pbix](v1_P7.pbix) · [分角色交接计划](M6_Handoff_Plan.md)

## 四页看板怎样使用

| 页签 | 操作 | 图上可复核的发现 | 管理动作 |
| --- | --- | --- | --- |
| Problem 7 Your own dashboard | 保持 Country 为全部，沿 7 月至次年 6 月读完整财年折线。选国家可看对应范围。 | 2017–18 财年峰值在 4 月，2,656 笔、$407,623.65。6 月为 2,057 笔、$260,943.34，净额低 35.98%，笔均由 $153.47 降至 $126.86。 | 将金额变化拆到入账月份、类别和贷记。单个完整财年的数据能够检验本年度的期末高点。 |
| Problem 7 Country detail | 从总览国家表右键 USA 或 INT，钻取到此页。直接点击新开文件的明细页签可看全公司。 | 跨 21 个月，INT 笔均 $205.41，USA 为 $138.65。INT 中单列的未分类住宿类别有 146 笔、$68,404.67，占国际净额的 27.36%。 | 国际交易单独抽样，先按同一商户类别比较，再检查差旅审批和原始发票。 |
| Problem 7 State and city | 分别按笔数和净额读两个州排名，点 IL 或 TX 观察城市表，再次点同一柱可清除选择。 | IL 占美国笔数 51.84%、净额 38.24%。TX 笔数第五、净额第二。IL 的 Peoria 有 6,553 笔、$420,521.32，East Peoria 有 5,748 笔、$619,422.05。 | 处理流程抽查按笔数分配，金额风险抽查再覆盖 TX 和 East Peoria。商户地址只支持商户所在地分析，员工行程要凭行程单确认。 |
| Problem 7 Spending drivers | 对照同刻度的 4 月与 6 月三类横条，先点左图 AIRLINES，再点右图 AIRLINES。下方三表同时取相应月份和类别。 | 公司净额减少 $146,680.31，其中航空减少 $100,956.41，占 68.83%。6 月航空共 42 笔，40 笔正额 $9,526.13 加上 2 笔贷记 −$13,067.12，净额为 −$3,540.99。 | 先将两笔贷记配回原票据，再核对记账与出行时间。现有字段不足以判定节约金额或退票原因。 |

英文说明中的金额和百分比是标明范围的参考读数。切片、钻取和横条点选会重算数据视觉对象。美国城市表的两列占比保持全美分母，切换 IL 或 TX 后仍然可以横向比较。[总览截图](Evidence/10_Overview.jpg) · [国家钻取](Evidence/12_INT_Drill.jpg) · [伊利诺伊州](Evidence/14_US_IL.jpg) · [六月航空](Evidence/18_June_Airlines.jpg)

## 口径与课堂示例的核对

- 原始 49,008 个唯一交易号覆盖 2017-03-01 至 2018-11-30，一个交易号计一笔。所有净额为税前美元，汇总带正负号的 `AMOUNT`。财年图按银行入账日取 2017-07-01 至 2018-06-30，27,919 笔、$3,913,419.22。两个月份图精确取 2018 年 4 月、6 月，两国均在范围内。
- 课堂州图提示从州下查城市。本版保留 50 个州和 DC，并列笔数、净额两种排名。美国合计 47,791 笔、$6,626,319.15。其余 1,217 笔均为 `COUNTRY=INT, STATE=NA`，在国家总览保留。若只看笔数前 20 个美国州级地区，合计 44,595 笔，即全美的 93.31%。示例中的城市名 PEORIA 在原数据横跨 IL 6,553 笔与 AZ 1 笔。城市表同时使用 `STATE` 和 `CITY`。[州汇总](Evidence/US_States.csv) · [州与城市](Evidence/US_Cities.csv)
- 两个月份图的三个类别来自全部 155 个活跃类别按「4 月净额减 6 月净额」降序排名。航空、酒店和餐馆分别贡献 $100,956.41、$24,166.20、$13,265.79。反向变化保留为负贡献，全部类别的差额加总为公司净降幅。借贷两表分别取正数及负数，零金额仍计入总笔数。六月 $13,000.00 一笔占当月航空贷记绝对额 99.49%，可用交易号 36198 和 36908 查原始凭证。[完整类别差额](Evidence/Category_Bridge.csv) · [正额与贷记分解](Evidence/Posting_Drivers.csv) · [两笔原交易](Evidence/June_Airline_Credits.csv)
- P4 按员工查全期间重复航空退货，M4 固定成果的门槛为至少三笔。P7 按两个入账月份比较全公司类别变动，六月的两笔航空贷记属于 P4 三名入选员工以外的交易。这解释了两题各自使用的筛选范围。[M4 度量值](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/88a3136954d0280e1cebde60aec61b5b985acff0/workspaces/R4_P4_P5/P4_P5_Measures.dax) · [M4 员工结果](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/88a3136954d0280e1cebde60aec61b5b985acff0/workspaces/R4_P4_P5/P4_Employees_Desktop.csv)

课程要求为额外看板、图上证据与发现，P7 英文解释总数不超过 600 词。课堂纪要与三张展示图用于核对“概览、明细、解释”的阅读顺序。本组采用双排名、美国双分母及正负入账拆分作为扩展设计。[作业指南第 3、6 页](<../../Assignment_3/Group Project Assignment 3 - MS POWER BI.pdf>) · [评分表](<../../Assignment_3/Grading Rubrics Assignment 3 - MS POWER BI.pdf>) · [Lab Seminar 交叉校验报告](<../../Assessment 3 Lab Seminar交叉校验报告.docx>)

## 成员六的实测与复算

Windows Power BI Desktop 商店版 2.160.1151.0 x64。实测使用交付文件的等哈希独立副本，读取本地缓存。证据 10–19 属于本次版本。01–09 保留上版基线、切片、财月点选与钻取的历史实测。[上一版固定回执](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/8be6e5aca28c98b74b17d1811601e89975231838/workspaces/R6_P7/README.md)

| 实测路径 | 本次观察到的结果 | 证据 |
| --- | --- | --- |
| 总览、直入明细、分别从两个国家钻取 | 直接进入时 49,008 笔。USA 47,791 笔、$6,626,319.15。INT 1,217 笔、$249,984.48，首位是未分类住宿。 | [总览](Evidence/10_Overview.jpg) · [直入](Evidence/11_Country_Direct.jpg) · [INT](Evidence/12_INT_Drill.jpg) · [USA](Evidence/19_USA_Drill.jpg) |
| 美国全范围 → IL → TX | 默认两占比均 100%。IL 为 51.84% 和 38.24%。TX 为 3.32% 和 7.40%，Houston 为 700 笔、$276,639.50。 | [全美](Evidence/13_US_All.jpg) · [IL](Evidence/14_US_IL.jpg) · [TX](Evidence/15_US_TX.jpg) |
| 两月全类别 → 4 月航空 → 6 月航空 | 两月合计 4,713 笔。4 月航空为 110 笔正额、$97,415.42，贷记表空。6 月为 42 笔，正额和贷记两张表能重构净额。 | [两月基准](Evidence/16_Drivers_All.jpg) · [4 月航空](Evidence/17_Drivers_Airlines.jpg) · [6 月航空](Evidence/18_June_Airlines.jpg) |

从该副本的本地 Analysis Services 引擎执行 DAX，逐项对照固定原始 CSV，以十进制金额独立汇总。七张汇总 CSV 共 2,971 组，另两笔贷记的日期、交易号、商户、金额逐行匹配。成员二工作簿 `P6-P7 Evidence` 的两国和全部 21 个月的笔数、净额、笔均均一致，两国净额占比也已复算。M2 独立签收成品图文仍待回执。[DAX 查询](P7_Verification.dax) · [复算脚本](verify_p7.py) · [国家](Evidence/Country_scope.csv) · [财月](Evidence/FY_monthly.csv) · [类别](Evidence/Category_detail.csv)

四页均为 1280 × 720。仓库计词器将全部 P7 文本框连同标题和操作提示计入，分页面为 130、63、134、89 词，合计 **416 词**。整份文件 10 个报表页、零地图。P1–P6 的报表页面定义与课程原件逐项相等。嵌入模型 SHA-256 为 `af829ddc7bd5f4866cff06e78529d9604c9cdf51f789632c12cacba64be9db04`，与最新 M1 基线相同。两项美国份额分母使用本次冻结数据的全期值，接受不同数据版本时由 M7 重新核数。[M1 范围回执](M1_D3_Receipt.md)

## 固定输入与复核命令

| 角色与文件 | 输入 SHA-256 |
| --- | --- |
| [M1 基线 PBIX](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/b910c966ace096a7b970737e1e0260100275e9d3/workspaces/R1_Baseline/v0_Baseline_Inspected.pbix) | `721421d52963c9965e9343a10fd64f5e5cb25d579693ebbbca2409b613c0ec0b` |
| [M1 完整交易 CSV](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/b910c966ace096a7b970737e1e0260100275e9d3/workspaces/R1_Baseline/Baseline_Summary_Exports/TRANSACTIONS_full.csv) | `d8e6becdb9e66578f4493b6d19cc53b3e4619434289207fcc4bddbe50872ca56` |
| [M2 计算口径](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/f525e815ac090e09356561952ca2df3a45f93547/workspaces/R2_Reconciliation/KPI_Calculation_Spec.md) | `001243df7c771b4a28915cdcf9da4704aef40ac5dcd7444b23a37fd8c559794d` |
| [M2 工作簿](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/f525e815ac090e09356561952ca2df3a45f93547/workspaces/R2_Reconciliation/Reconciliation_Workbook.xlsx) | `f14a21cedebfb9cf0f1700f5f404d8b706873e952ebd96f042545e80fd962272` |
| [M2 英文草稿](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/f525e815ac090e09356561952ca2df3a45f93547/workspaces/R2_Reconciliation/P6_P7_Narratives_Draft.md) | `8ac38c2f97007dc80371879bce6a29a95a81fabfe5a4db921e5cc7055686f291` |

交付文件 `v1_P7.pbix` 的 SHA-256 为 **`7d32460c6ffd875ed838e3afa7e523101c9481fcc0e4db5fe5498c2f2059dcef`**。在取得固定 M1 提交的仓库根目录运行以下命令。可将经核验的 M1 原始 CSV 作为脚本的位置参数。使用已安装 openpyxl 的 Python，再加 `--m2-workbook` 和下载的 M2 工作簿路径，即可复核上述 23 行。[本批 SQL 日志](../../handoff_logs/entries/20261201_2239_M6_seminar_dashboard.sql)

```text
python -X utf8 workspaces/R6_P7/verify_p7.py
python -X utf8 handoff_logs/query_logs.py --check --summary
python -X utf8 scripts/verify_cw3_repo.py --pbix workspaces/R6_P7/v1_P7.pbix
```
