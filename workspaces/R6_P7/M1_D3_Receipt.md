# M6 给 M1 的 D3 国家范围回执

M6 已按 M1 固定交接计划，在本机 Power BI Desktop 2.160.1151.0 x64 实测三条进入路径。全公司总览和国家明细包含 USA、INT，国家行钻取会把选中的国家传给明细页。新增的美国州和城市页有明确的美国范围，支出变动页覆盖两个国家。**本机 D3 检查通过。** 回执交 M1 登记采纳，副本供 M2 核分母、M7 集成。[M1 来源计划](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/b910c966ace096a7b970737e1e0260100275e9d3/workspaces/R1_Baseline/HANDOFF_PLAN.md) · [M6 交付文件](v1_P7.pbix)

| 固定输入 | SHA-256 |
| --- | --- |
| M1 `b910c966ace096a7b970737e1e0260100275e9d3` 基线 PBIX | `721421d52963c9965e9343a10fd64f5e5cb25d579693ebbbca2409b613c0ec0b` |
| 同提交的 HANDOFF_PLAN.md | `de56735718dde2a2640d33d2ed749e89cc56df271161b2bec0946f79178d1686` |
| 同提交的 Model_Baseline_Freeze.md | `a386a0ffc1fd40bab196d427e29bb7d1f9f98390920a7f5cc39c58593e73e4fc` |
| 同提交的 TRANSACTIONS_full.csv | `d8e6becdb9e66578f4493b6d19cc53b3e4619434289207fcc4bddbe50872ca56` |
| M2 `f525e815ac090e09356561952ca2df3a45f93547` 工作簿 | `f14a21cedebfb9cf0f1700f5f404d8b706873e952ebd96f042545e80fd962272` |

M1 在原备用页的 Drill-through 区确认了固定 USA，并以临时视觉对象读出 47,791 笔，随后恢复基线。M6 核对该提交的计划、冻结说明和证据文件，并在自己角色目录保存独立副本制作 P7。M6 保留 COUNTRY 钻取字段、页面绑定和“保留所有筛选器”，清除原备用页上保存的 USA 值。州及城市三个数据视觉各自使用 `COUNTRY=USA`，其余 P7 页保持各自声明的范围。[基线钻取区](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/b910c966ace096a7b970737e1e0260100275e9d3/workspaces/R1_Baseline/Evidence/11_Page8_USA_Drillthrough.png) · [基线计数](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/b910c966ace096a7b970737e1e0260100275e9d3/workspaces/R1_Baseline/Evidence/12_Page8_USA_47791_TemporaryVisual.png) · [基线恢复](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/b910c966ace096a7b970737e1e0260100275e9d3/workspaces/R1_Baseline/Evidence/13_Page8_Restored_8Pages.png)

| 本机操作 | 预期 | 实际结果与证据 |
| --- | --- | --- |
| 新开等哈希副本，查看总览，再直接进入国家明细 | 两国，49,008 笔 | 两页均为 $6,876,303.63，明细钻取区为全部。[总览](Evidence/10_Overview.jpg) · [直接进入](Evidence/11_Country_Direct.jpg) |
| 从总览 INT 行钻取 | 1,217 笔 | $249,984.48，笔均 $205.41，钻取区为 INT。[INT](Evidence/12_INT_Drill.jpg) |
| 回总览，从 USA 行重新钻取 | 47,791 笔 | $6,626,319.15，笔均 $138.65，钻取区为 USA。[USA](Evidence/19_USA_Drill.jpg) |
| 进入美国页，点 IL 后切换 TX | 美国分母固定，城市随州改变 | 全美 47,791 笔。IL 24,773 笔，TX 1,589 笔，各计全美的 51.84%、3.32%。[美国](Evidence/13_US_All.jpg) · [IL](Evidence/14_US_IL.jpg) · [TX](Evidence/15_US_TX.jpg) |

预期与观察数据一致。新交付物 SHA-256 为 `7d32460c6ffd875ed838e3afa7e523101c9481fcc0e4db5fe5498c2f2059dcef`。M2 工作簿两国值、同一副本的 DAX 导出及 M1 原始交易的十进制复算均一致。第一页的国家切片与财年折线选点在上一版另有截图，本次聚焦直接访问、跨页国家切换及新增页面。M2、M5 的独立复核和 M8 的第二台 Windows 验收由对应成员记录。[复核与交接范围](M6_Handoff_Plan.md) · [本轮 SQL 日志](../../handoff_logs/entries/20261201_2239_M6_seminar_dashboard.sql)
