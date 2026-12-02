# M6 给 M1 的 D3 国家范围回执

M6 在官方主 P7 页保留两国总览，将官方备用页用于四月与六月的公司比较。备用页原有的 USA 页面筛选和跨页钻取入口已在成员六副本中清除，两页均可直接进入。首页两国圆环及国家表控制类别和财年，三个美国地理视觉各有独立的 USA 筛选。[M1 固定计划](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/b910c966ace096a7b970737e1e0260100275e9d3/workspaces/R1_Baseline/HANDOFF_PLAN.md) · [M1 原筛选截图](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/b910c966ace096a7b970737e1e0260100275e9d3/workspaces/R1_Baseline/Evidence/11_Page8_USA_Drillthrough.png)

| 输入或成品 | SHA-256 |
| --- | --- |
| [M1 基线](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/b910c966ace096a7b970737e1e0260100275e9d3/workspaces/R1_Baseline/v0_Baseline_Inspected.pbix) | `721421d52963c9965e9343a10fd64f5e5cb25d579693ebbbca2409b613c0ec0b` |
| [M1 计划](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/b910c966ace096a7b970737e1e0260100275e9d3/workspaces/R1_Baseline/HANDOFF_PLAN.md) | `de56735718dde2a2640d33d2ed749e89cc56df271161b2bec0946f79178d1686` |
| [M1 模型冻结说明](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/b910c966ace096a7b970737e1e0260100275e9d3/workspaces/R1_Baseline/Model_Baseline_Freeze.md) | `a386a0ffc1fd40bab196d427e29bb7d1f9f98390920a7f5cc39c58593e73e4fc` |
| [M1 完整 CSV](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/b910c966ace096a7b970737e1e0260100275e9d3/workspaces/R1_Baseline/Baseline_Summary_Exports/TRANSACTIONS_full.csv) | `d8e6becdb9e66578f4493b6d19cc53b3e4619434289207fcc4bddbe50872ca56` |
| [M2 工作簿](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/f525e815ac090e09356561952ca2df3a45f93547/workspaces/R2_Reconciliation/Reconciliation_Workbook.xlsx) | `f14a21cedebfb9cf0f1700f5f404d8b706873e952ebd96f042545e80fd962272` |
| [M6 双页成品](v1_P7.pbix) | `6e197e5bbf1b2fffb7a2991c53c17dcb2a6f60704ef8cc30c289b8e79bcc1885` |

在 Windows Power BI Desktop 2.160.1151.0 x64 中打开与成品哈希相同的独立副本。预期的筛选范围及实际读数如下。

| 实测路径 | 预期范围 | 实际读数 |
| --- | --- | --- |
| 首次打开主 P7 | 国家与商户类别为两国全期，城市仅美国 | 全期 49,008 笔、$6,876,303.63。城市合计 47,791 笔、$6,626,319.15。[默认总览](Evidence/27_Exposure.jpg) |
| 在圆环先点 INT，再点 USA | 商户类别与财年图随国家选择，地理视觉保留全美 | INT 为 1,217 笔、$249,984.48、均值 $205.41，未分类住宿占 27.36%。USA 为 47,791 笔、$6,626,319.15、均值 $138.65。[INT](Evidence/28_INT_Donut.jpg) · [USA](Evidence/29_USA_Donut.jpg) |
| 在左侧两个州排名分别点 IL、TX | 城市明细取所选州，百分比沿用全美分母 | IL 为 24,773 笔，占全美笔数 51.84%、净额 38.24%。TX 为 1,589 笔，相应为 3.32% 和 7.40%。[IL](Evidence/30_IL_Cities.jpg) · [TX](Evidence/31_TX_Cities.jpg) |
| 打开 Spending drivers | 两国的四月和六月 | 公司四月 2,656 笔、$407,623.65，六月 2,057 笔、$260,943.34。[页面](Evidence/32_Spending_Drivers.jpg) · [独立对账](Evidence/Movement_Totals.csv) |
| 点瀑布图的 June | 最下方单看六月，公司比较区保留两月基准 | 底表为六月 2,057 笔。类别表仍有四月与六月两项合计，净差额 −$146,680.31。[端点实图](Evidence/36_June_Endpoint.jpg) |

**M6 本机 D3 范围通过。** 模型中新增显示列与度量值的核对证据已随本批归档。请 M1 对上述两页的范围登记采纳、需补测或待决定，并把本人角色分支的固定回执交 M6。M5 复点和 M8 跨机测试按当前交接计划进行。[模型记录](Evidence/P7_Model_Audit.json) · [交接计划](M6_Handoff_Plan.md) · [本批 SQL](../../handoff_logs/entries/20261202_1006_M6_spend_movement.sql)
