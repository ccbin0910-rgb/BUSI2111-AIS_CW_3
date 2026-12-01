# 成员六交付回执 · Problem 7 采购卡支出分析

成员六在 `role/M6` 交付 [v1_P7.pbix](v1_P7.pbix)。在 Power BI Desktop 打开后，首页是 `Problem 7 Your own dashboard`，可从国家表右键钻入 `Problem 7 Country detail`。本次范围为 P7 两页。M6 本机已核验图表、国家切片、两国钻取和财月联动。M2、M5 的独立回执待收，整批状态为 `PARTIAL`。[分角色交接计划](M6_Handoff_Plan.md)

## 给 JJ 的两项发现

| 决策问题 | 图上读数 | 可采取的行动 |
| --- | --- | --- |
| 财年末是否是支出高点？ | 2017–18 财年的峰值在 2018 年 4 月，2,656 笔合计 $407,623.65，笔均 $153.47。6 月为 2,057 笔、$260,943.34、笔均 $126.86。6 月净额比 4 月低 35.98%。 | 同时核对笔数和单笔金额，再抽查两个月的发票、退款及入账时间，确认差额来源。 |
| 按笔数抽样是否足以覆盖国际交易？ | 全期间 INT 为 1,217 笔、$249,984.48，占净支出的 3.64%，笔均 $205.41。USA 为 47,791 笔、$6,626,319.15，笔均 $138.65。 | 单列国际交易样本，按商户类别查看金额，再核对发票与差旅审批。 |

全期间为 2017-03-01 至 2018-11-30。折线只取入账日 2017-07-01 至 2018-06-30，合计 27,919 笔、$3,913,419.22。使用 M1 模型现有的三个 `Scatter*` 度量值统计交易号、汇总和平均 `AMOUNT`。金额按税前美元计算，退款和零金额交易纳入笔数。笔均为当前范围的净额除以交易笔数。国家占比的分母是全期间 $6,876,303.63，六月降幅的分母是四月净额。折线使用现有自动日期表的月份，按该月首个实际入账日升序排成 7 月至次年 6 月。右侧英文说明保留全公司基准，图表随选择重算。

## 桌面实测与 D3 处置

Windows，Microsoft Power BI Desktop 商店版 `2.160.1151.0 x64`。原始备用页的普通页面筛选区为空，钻取区保存了 `COUNTRY = USA`，且开启“保留所有筛选器”。M6 清除了固定的 USA 值，保留 COUNTRY 钻取字段和筛选传递。发布文件默认打开总览，已保存的切片范围为全部。实测使用与交付文件 SHA-256 相同的 `P7_UAT.pbix` 副本，截图 01 记录基线，02–09 记录交付版本。读取本机缓存，未刷新指向原作者路径的 Excel 数据源。

| 操作 | 观察到的结果 | 证据 |
| --- | --- | --- |
| 打开基线备用页，再打开交付版总览 | 基线显示“COUNTRY 等于 USA”。交付版显示 USA 和 INT，合计 49,008 笔、$6,876,303.63、笔均 $140.31。 | [原始钻取区](Evidence/01_Baseline_USA.jpg) · [交付总览](Evidence/02_Overview_All.jpg) |
| 新开交付副本后直接点明细页签 | 钻取区显示“全部”。国家表与类别表均为 49,008 笔、$6,876,303.63。 | [直接进入明细](Evidence/03_Detail_Direct_All.jpg) |
| 在总览右键 USA 行，选择钻取至明细 | 47,791 笔、$6,626,319.15。首位类别 HOTELS/MOTELS/INNS/RESORT 为 2,125 笔、$629,104.78。 | [USA 钻取](Evidence/04_Drill_USA.jpg) |
| 返回总览，从 INT 行钻入同一页 | 1,217 笔、$249,984.48。首位类别 LODGING-HOTELS,MOTELS,RESORTS-NOT CLASSIFIED 为 146 笔、$68,404.67。 | [INT 钻取](Evidence/05_Drill_INT.jpg) |
| 右上切片器勾选 INT，再取消 | 柱图和国家表只显示 INT，财年折线同步变化。取消后两国及 49,008 笔总计恢复。 | [选中 INT](Evidence/06_Slicer_INT.jpg) · [清除切片](Evidence/07_Slicer_Reset.jpg) |
| 全部国家下依次点击 April、June | 国家表分别回到 2,656 笔、$407,623.65 与 2,057 笔、$260,943.34。两处笔均为 $153.47、$126.86，再点同一数据点可清除选择。 | [四月](Evidence/08_April_Point.jpg) · [六月](Evidence/09_June_Point.jpg) |

## 复算、完整性与验收范围

- [国家汇总](Evidence/Country_scope.csv)、[财年月份](Evidence/FY_monthly.csv)、[类别明细](Evidence/Category_detail.csv) 均由同一验收副本的本地 Analysis Services 引擎执行 [P7_Verification.dax](P7_Verification.dax) 导出。每个 CSV 的 `All` 是单列的全公司汇总，使用时选定一个范围，避免与 USA、INT 相加重复计数。
- 从 M1 的 49,008 个唯一交易号逐行用十进制定点金额复算。国家 3 组、财月 36 组、类别 535 组，共 574 组，逐键核对笔数、净额和笔均，国家占比另行核对，差异均为零。另与 M2 工作簿 `P6-P7 Evidence` 中两国及本财年 12 个月的数据逐项核对。
- 英文正文沿用 M2 的已发布发现并压缩为两段。仓库计词器计算两段共 **100 词**，把两个 P7 页面所有文本框连同标题、范围与操作说明一并计入为 **192 词**（133 + 59）。两页均为 1280 × 720。全文件 8 页零地图，P6 的原散点图仍保留至少 100 笔的筛选。
- 交付 PBIX 的 SHA-256 为 `e966a78239dcfa59b0fac516aebcd8ead054be936959a54642c3601b68cd5c59`。内嵌 `DataModel` 与 M1 最新冻结模型逐字节一致，SHA-256 为 `af829ddc7bd5f4866cff06e78529d9604c9cdf51f789632c12cacba64be9db04`。为兼容本库校验器，报表以课程文件的 `Report/Layout` 格式交接。前六页使用课程原页面定义；M1 冻结版的 TAX 显示属性随模型保留。
- M2 核对最终图表与英文、M5 独立复点、M7 集成、M8 跨机终验及 M6 成员本人的签收均待相应人员执行。本轮由 Codex 在 M6 的 Windows 机器操作，未代签人员回执。与 P6 的互审待 M5 提供自己的固定 PBIX 版本。

已取得本仓库角色分支时，在仓库根目录可运行下列命令。也可将固定原始 CSV 的本地路径作为 `verify_p7.py` 的唯一参数。各角色回执及其固定提交按 [交接计划](M6_Handoff_Plan.md) 返回。[本轮 SQL 日志](../../handoff_logs/entries/20261201_2157_M6_p7_dashboard.sql)

```text
python -X utf8 workspaces/R6_P7/verify_p7.py
python -X utf8 handoff_logs/query_logs.py --check --summary
python -X utf8 scripts/verify_cw3_repo.py --pbix workspaces/R6_P7/v1_P7.pbix
```

## 固定输入

| 固定版本 | 使用文件 | 文件 SHA-256 |
| --- | --- | --- |
| M1 · `0c89954` | [检查后的基线 PBIX](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/0c89954ef99ae74379c21cec4a8cf9951b290b58/workspaces/R1_Baseline/v0_Baseline_Inspected.pbix) | `4d7753f913795630625f656f9bd11e83f8164dad20f2e99c8204c858c621a753` |
| M1 · `0c89954` | [模型冻结说明](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/0c89954ef99ae74379c21cec4a8cf9951b290b58/workspaces/R1_Baseline/Model_Baseline_Freeze.md) | `346e660527ccccc40fd9179dcbda4e181abff236dba960f2d1731d41c457dce7` |
| M1 · `0c89954` | [完整交易 CSV](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/0c89954ef99ae74379c21cec4a8cf9951b290b58/workspaces/R1_Baseline/Baseline_Summary_Exports/TRANSACTIONS_full.csv) | `d8e6becdb9e66578f4493b6d19cc53b3e4619434289207fcc4bddbe50872ca56` |
| M2 · `f525e81` | [KPI 口径](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/f525e815ac090e09356561952ca2df3a45f93547/workspaces/R2_Reconciliation/KPI_Calculation_Spec.md) | `001243df7c771b4a28915cdcf9da4704aef40ac5dcd7444b23a37fd8c559794d` |
| M2 · `f525e81` | [对账工作簿](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/f525e815ac090e09356561952ca2df3a45f93547/workspaces/R2_Reconciliation/Reconciliation_Workbook.xlsx) | `f14a21cedebfb9cf0f1700f5f404d8b706873e952ebd96f042545e80fd962272` |
| M2 · `f525e81` | [P7 英文草稿](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/f525e815ac090e09356561952ca2df3a45f93547/workspaces/R2_Reconciliation/P6_P7_Narratives_Draft.md) | `8ac38c2f97007dc80371879bce6a29a95a81fabfe5a4db921e5cc7055686f291` |

课程依据见[作业指南第 3、6 页](<../../Assignment_3/Group Project Assignment 3 - MS POWER BI.pdf>)与[评分表](<../../Assignment_3/Grading Rubrics Assignment 3 - MS POWER BI.pdf>)。组内实施依据为 [02 技术蓝图第 7、9 节](../../02_最终版PowerBI架构蓝图与技术规范.md)与 [03 成员六 SOP](../../03_八人傻瓜式分工SOP与AI_Prompt手册.md)。
