# M6 给 M1 的 D3 国家范围回执

本次交付恢复官方主 P7 单页。国家分析支持全公司、USA、INT 三种范围，州和城市三个视觉固定在 USA。原备用页在课程模板上存有 USA 钻取筛选，本版在 M6 副本中移除该备用页及旧跨页入口，改为在主 P7 页点国家行。M1 可按下列结果登记新的 D3 范围。[M1 固定计划](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/b910c966ace096a7b970737e1e0260100275e9d3/workspaces/R1_Baseline/HANDOFF_PLAN.md) · [M1 原页筛选截图](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/b910c966ace096a7b970737e1e0260100275e9d3/workspaces/R1_Baseline/Evidence/11_Page8_USA_Drillthrough.png) · [上一版 D3 回执](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/c92f26d5dedc5c9cb3526c13b1dd969af86ff56e/workspaces/R6_P7/M1_D3_Receipt.md)

| 输入或成品 | SHA-256 |
| --- | --- |
| M1 `b910c966ace096a7b970737e1e0260100275e9d3` 基线 PBIX | `721421d52963c9965e9343a10fd64f5e5cb25d579693ebbbca2409b613c0ec0b` |
| 同提交 HANDOFF_PLAN.md | `de56735718dde2a2640d33d2ed749e89cc56df271161b2bec0946f79178d1686` |
| 同提交 Model_Baseline_Freeze.md | `a386a0ffc1fd40bab196d427e29bb7d1f9f98390920a7f5cc39c58593e73e4fc` |
| 同提交 TRANSACTIONS_full.csv | `d8e6becdb9e66578f4493b6d19cc53b3e4619434289207fcc4bddbe50872ca56` |
| [M2 固定工作簿](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/f525e815ac090e09356561952ca2df3a45f93547/workspaces/R2_Reconciliation/Reconciliation_Workbook.xlsx) | `f14a21cedebfb9cf0f1700f5f404d8b706873e952ebd96f042545e80fd962272` |
| [本次 M6 单页成品](v1_P7.pbix) | `68333095ac433ef9c1684ef583784934faa81915f1ffba9712bdf974fa7aa627` |

在 Windows Power BI Desktop 2.160.1151.0 x64 打开成品的等哈希独立副本，在同一页实测以下路径。

| 操作 | 预期 | 实际与证据 |
| --- | --- | --- |
| 打开或清除选择 | 国家和类别均为两国全期 | 49,008 笔，$6,876,303.63，笔均 $140.31。城市表另列美国合计 47,791 笔。[默认视图](Evidence/20_Single_Page.jpg) |
| 在国家表点 INT | 类别表和财年折线取国际交易 | 类别合计 1,217 笔、$249,984.48，笔均 $205.41。未分类住宿占 INT 净额 27.36%。折线同步变化，美国城市合计仍为 47,791 笔。[国际](Evidence/21_Single_INT.jpg) |
| 切换 USA | 类别表和财年折线取美国交易 | 类别合计 47,791 笔、$6,626,319.15，笔均 $138.65。[美国](Evidence/22_Single_USA.jpg) |
| 清除国家选择，分别点 IL 和 TX | 城市随州变化，两项百分比继续使用全美国分母 | IL 为 24,773 笔，占全美笔数 51.84%、净额 38.24%。TX 为 1,589 笔，相应为 3.32% 和 7.40%。[IL](Evidence/23_Single_IL.jpg) · [TX](Evidence/24_Single_TX.jpg) |

**M6 本机 D3 范围通过。** 两国数据同时与本地引擎、固定原始 CSV、M2 工作簿相符。M1 请在本人目录登记采纳、需补测或待决定并回传固定链接。M7 请保留同页两国选择、美国三个视觉的局部筛选和城市份额分母。M5 的独立复点与 M8 的跨机验收由相应成员交回。[角色交接](M6_Handoff_Plan.md) · [本批 SQL](../../handoff_logs/entries/20261201_2325_M6_official_single_page.sql)
