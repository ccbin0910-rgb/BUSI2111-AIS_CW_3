# 成员六交付回执 · Problem 7 采购卡支出分析

**当前增强候选见 [Integrated_Review](Integrated_Review/README.md)。** 本轮按成员授权优化全文件视觉，并实现审查清单、疑似重复、退款候选、门槛模拟和 CSV 交接。P7 两页保持左图右文，恢复日期滑块与 21 个月批次图，第二页加入正额/贷记对照。共 10 页、83 项英文帮助；M6 本机已实测，M2/M7/M8 待本版回执。[候选 PBIX](Integrated_Review/GroupNo_dataanalytics_Enhanced_Candidate.pbix) · [测试与方法](Integrated_Review/Validation_and_Methods.md) · [本轮仓库交接](Integrated_Review/Handoff.md)

## 归档 · 12 月 7 日 v3 英文显示

**当前交付为 [v3_P7.pbix](v3_P7.pbix)。** 第 7、8 页在中文 Power BI Desktop 中也显示英文合计、国家选项和瀑布图标签。其他 150 个类别在四月至六月合计减少 $23,051.36，点选该组可查看两个端点的入账明细。M7 集成时须一并迁入新的英文分组列。 [采购集中度](Evidence/66_v3_Procurement_EN.png) · [支出变动](Evidence/67_v3_Spending_EN.png) · [本轮实测和 M2、M7、M8 交接](P7_v3_English_Display_Receipt.md)

## 归档 · v2 分析更新

**12 月 7 日 v2 分析更新。** 打开后选底部第 7、8 页。第一页追踪四月国际采购前五名在其余 20 个月的表现；第二页展示两笔航空贷记对公司降幅的影响，并给出供查票的交易。两页保留官方左图右文布局。下载所在提交中的文件以锁定版本。[采购集中度](Evidence/58_v2_Procurement.jpg) · [支出变动](Evidence/59_v2_Spending.jpg) · [本版交接与实测](P7_v2_Review_and_Handoff.md)

M2 已回执采纳 v1 的数据及英文。v2 已写明国际四月共 21 笔，并将新增比较交给 M2、M7、M8 分别复核、集成和跨机验收。[M2 已收回执](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/387f582be4327d77772fe630a5c8daa32fc16de7/workspaces/R2_Reconciliation/M6_P7_Review_Receipt.md) · [组员交接入口](M6_Handoff_Plan.md)

## 归档 · 12 月 3 日 v1 计算口径与证据

打开 [v1_P7.pbix](v1_P7.pbix) 后，第一页可以从供应商排名找到一笔待核发票，第二页解释 2018 年四月至六月的公司净支出变动。两页沿用课程模板的左图右文布局和本机现有页签名 **Problem 7 Dashboard 1**、**Problem 7 Dashboard 2**。[第一页全貌](Evidence/38_Procurement_Review.jpg) · [第二页全貌](Evidence/44_Spending_Drivers.jpg) · [交接计划](M6_Handoff_Plan.md)

**2026-12-03 集成状态。** P7 的 M6 固定源文件为 `c8b2b85`，可供 M7 迁移。M1 已采纳 D3，M5 已回交复点，M2 当时待回，已在 12 月 7 日收件。M6 在本机重开 GitHub 下载件，另向 M5、M2、M7 交回 P6 互审与一屏排版证据。[P7 联审结案](P7_Joint_Review_Closeout.md) · [P6 互审回执](M5_P6_Review_Receipt.md)

## 第一页 · 哪些商户值得先查合同或发票？

左侧第一行选择国家和银行入账日期，并列显示前五商户占比、前五净额和范围内全部净额。其下为可排序的商户表和交易明细。右栏的英文分析分别标明全期、国际全期和国际单月三种范围。

| 选择范围 | 前五商户净额 / 所选范围净额 | 前五占比 | 前五涉及笔数 / 范围总笔数 |
| --- | ---: | ---: | ---: |
| 全部，2017 年 3 月至 2018 年 11 月 | $714,241.14 / $6,876,303.63 | 10.39% | 4,193 / 49,008 |
| USA，全期 | $713,645.70 / $6,626,319.15 | 10.77% | 4,185 / 47,791 |
| INT，全期 | $51,531.62 / $249,984.48 | 20.61% | 23 / 1,217 |
| INT，2018 年 4 月 | $3,491.53 / $4,188.69 | 83.36% | 5 / 21 |

- **决定先查哪份凭证。** 全期 12,807 个账单商户名称中，UNITED AIRLINES 以 548 笔、$250,446.68 居首。在商户表点该行，右边出现 2017 年 9 月 29 日的交易号 **15923**、$13,000.00，可据此调发票核对票价条款。榜内两项 Amazon 名称保留原始记录，合并合同敞口前需核对供应商主档。[交易号实图](Evidence/39_United_Receipt.jpg) · [前五明细](Evidence/Merchant_top5.csv)
- **判断集中度是否稳定。** 选 INT 后，EURAIL 有 5 笔、$17,217.00。再将起止日期设为 2018 年 4 月 1 日与 4 月 30 日，当月前五名各只有一笔。83.36% 足以定位要复核的采购用途。评估长期议价空间还需比较其他月份。点类别 AIRLINES，明细缩为交易号 **30675**、**31742**，合计 $1,025.81。再次点同一行可清除该高亮选择。[国际全期](Evidence/40_International_Scope.jpg) · [EURAIL 明细](Evidence/41_Eurail_Postings.jpg) · [国际四月](Evidence/42_April_INT.jpg) · [类别追查](Evidence/43_Airline_Category_Trace.jpg)
- **按抽样目的读地理分布。** 左下州图把全美笔数份额和净额份额并排展示。IL 占全美笔数 51.84%、净额 38.24%。点 IL 可查看州内各城市。商户所在地可帮助选取流程抽样地。复核高金额审批时，可按净额重新选择样本。州和城市使用固定全美全期分母。其他标为 *In scope* 的视觉随国家和日期变化，财年折线显示所选范围与 2017 年 7 月至 2018 年 6 月的交集。[IL 城市](Evidence/48_Illinois_Cities.jpg) · [USA 选择](Evidence/49_USA_Country.jpg) · [州数据](Evidence/US_States.csv) · [城市数据](Evidence/US_Cities.csv)

**口径。** 交易按银行入账日归期，税前净额取带符号的 `AMOUNT`，贷记保留负号。每个 `MERCHANT` 按账单原名称列示，前五按分币净额降序、原名称升序选取。前五占比的分母是当前国家及日期的全体商户净额，排名表每一行也使用该分母。实测 INT 在 2017-03-09 净额为 −$885.25，百分比留空。2017-04-03 只有两家商户，净额 $76.46，前五占 100%。无入账日期的金额及占比均为空。[66 组范围汇总](Evidence/Merchant_scope.csv) · [单日及空范围](Evidence/Merchant_edge_checks.csv) · [国家](Evidence/Country_scope.csv) · [类别](Evidence/Category_detail.csv)

## 第二页 · 公司净支出为何减少？

1. **先看公司变化，再看瀑布。** 四月总净额 $407,623.65，六月 $260,943.34。82 个类别合计减少 $233,202.27，73 个类别合计增加 $86,521.96，抵消减少额的 37.10%。公司净支出减少 **$146,680.31（35.98%）**。瀑布单列绝对变动最大的五类，其余 150 类合计减少 $23,051.36。[本版瀑布与金额卡](Evidence/44_Spending_Drivers.jpg) · [公司勾稽](Evidence/Movement_Totals.csv)
2. **换分母解释前三大降幅。** 航空、酒店和餐馆合计减少 $138,388.40，占公司净降幅 **94.35%**，占所有下降类别减少额 **59.34%**。净额分母已经扣除增长类别的抵消。七列表保留两个月任一月有交易的全部 155 类、各月净额与笔数、差额及其占公司净降幅的比重。反向排序可看到助听器商户从 $843.00 增到 $8,289.07。[完整类别表](Evidence/Category_Bridge.csv)
3. **点 Airlines，核对六月贷记。** 航空正额由四月 $97,415.42 降至六月 $9,526.13，这部分解释航空自身降幅的 87.06%。六月另有两笔贷记，共 −$13,067.12，使航空净额降至 −$3,540.99。可用 **36198** 和 **36908** 调原机票与贷记凭证，再判断节约金额。[本版航空选择](Evidence/45_Airline_Credits.jpg) · [两笔贷记](Evidence/June_Airline_Credits.csv) · [各月正负入账](Evidence/Posting_Drivers.csv)

首页用 **Spending drivers →** 进入两国、两个月的固定公司比较。第二页瀑布与类别表可筛选底部收支明细，金额卡和类别变动表保留公司基准。点 **← Procurement review** 可回首页，国家和日期保留。M6 在 Desktop 编辑视图中选中按钮后按 `Ctrl+Enter` 实测往返。重置首页国家与日期后，核对 10.39% 和 $6,876,303.63。[返回国际四月](Evidence/46_Return_April_INT.jpg) · [重置](Evidence/47_Reset.jpg)

## 模板、模型与本机验收

- 两个官方右栏保留原始位置、尺寸和容器。首页有 11 个数据视觉、两个切片器和一个导航按钮。第二页有 6 个数据视觉和一个导航按钮。两页右栏英文分别 152、160 词，含页眉的文本框分别 162、171 词，合计 **333／600 词**。全文件零地图，前六个官方页面逐项比对一致。[作业指南](<../../Assignment_3/Group Project Assignment 3 - MS POWER BI.pdf>) · [评分表](<../../Assignment_3/Grading Rubrics Assignment 3 - MS POWER BI.pdf>) · [课堂校验](<../../Assessment 3 Lab Seminar交叉校验报告.docx>)
- 本次增加三个商户度量。相对 M1，完整 P7 依赖九个度量和一个隐藏类别显示列。重开模型后逐项对照，两版继承的模型定义一致，220 个原类别与显示标签一一对应。相对上一份 M6 固定提交，PBIX 内变化位于数据模型、页面定义和语言架构。后者随本机已有官方页签名称一并保留。[商户度量](P7_Merchant_Measures.dax) · [类别度量与显示列](P7_Spend_Movement_Measures.dax) · [模型审核记录](Evidence/P7_Model_Audit.json)
- M6 在 Windows Power BI Desktop 2.160.1151.0 x64 重开等哈希成品，复点商户、类别、国家、日期、IL 城市、第二页航空和双向导航。12 份 DAX 导出均与 M1 固定逐笔数据独立复算，其中包含 66 组商户范围、330 条前五明细和 3 个边界日期。另核对 M2 工作簿两国及 21 个入账月份，并核验重开的全部 49,008 笔、11 个原字段。38–49 号截图对应本版。27–37 号截图归于上一次交付。[验证查询](P7_Verification.dax) · [复核脚本](verify_p7.py) · [D3 回执](M1_D3_Receipt.md) · [本轮 SQL](../../handoff_logs/entries/20261202_1054_M6_merchant_concentration.sql) · [上版固定记录](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/0d9fa9f347ba4b0a0c67194aa92c5ca8b55c79e9/workspaces/R6_P7/README.md)

## 固定输入与复核命令

| 文件 | SHA-256 |
| --- | --- |
| [M1 冻结基线](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/b910c966ace096a7b970737e1e0260100275e9d3/workspaces/R1_Baseline/v0_Baseline_Inspected.pbix) | `721421d52963c9965e9343a10fd64f5e5cb25d579693ebbbca2409b613c0ec0b` |
| [M1 完整交易 CSV](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/b910c966ace096a7b970737e1e0260100275e9d3/workspaces/R1_Baseline/Baseline_Summary_Exports/TRANSACTIONS_full.csv) | `d8e6becdb9e66578f4493b6d19cc53b3e4619434289207fcc4bddbe50872ca56` |
| [M2 口径](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/f525e815ac090e09356561952ca2df3a45f93547/workspaces/R2_Reconciliation/KPI_Calculation_Spec.md) | `001243df7c771b4a28915cdcf9da4704aef40ac5dcd7444b23a37fd8c559794d` |
| [M2 工作簿](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/f525e815ac090e09356561952ca2df3a45f93547/workspaces/R2_Reconciliation/Reconciliation_Workbook.xlsx) | `f14a21cedebfb9cf0f1700f5f404d8b706873e952ebd96f042545e80fd962272` |
| [M2 英文稿](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/f525e815ac090e09356561952ca2df3a45f93547/workspaces/R2_Reconciliation/P6_P7_Narratives_Draft.md) | `8ac38c2f97007dc80371879bce6a29a95a81fabfe5a4db921e5cc7055686f291` |
| [组内创意建议](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/6e8c8fb418bf9874ce65b1c795f2b109d831e509/关于创意与批判性思考的建议.md)，与本机附件一致 | `d1d271b0c2635415b742023f66c1783b90c1006545c66dc92e78100e34e14aab` |
| [上次 M6 双页文件](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/0d9fa9f347ba4b0a0c67194aa92c5ca8b55c79e9/workspaces/R6_P7/v1_P7.pbix) | `6e197e5bbf1b2fffb7a2991c53c17dcb2a6f60704ef8cc30c289b8e79bcc1885` |
| [12 月 3 日 M6 成品](v1_P7.pbix) | **`493110decf5310d9d5a211ce5bd38e467a43d31ef4dc597c94a371fc0076f468`** |

在仓库根目录运行下列命令。第一条读取 M1 的固定 Git 提交。需要复核 M2 时加 `--m2-workbook "工作簿路径"`（需 openpyxl）。以验证查询末尾的可选段导出完整交易后，加 `--desktop-facts "本地 CSV 路径"` 可再次逐笔比较。

```text
python -X utf8 workspaces/R6_P7/verify_p7.py
python -X utf8 handoff_logs/query_logs.py --check --summary
python -X utf8 scripts/verify_cw3_repo.py --pbix workspaces/R6_P7/v1_P7.pbix
```
