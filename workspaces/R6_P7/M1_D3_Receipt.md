# M6 给 M1 的 D3 国家范围回执

M6 采用官方主 P7 页作采购复核，备用页作两国四月与六月支出比较。两页初始均覆盖两国。首页国家与日期切片器作用于采购复核，州图及城市表各有固定 USA 筛选和全期分母。第二页的公司比较独立于首页选择。原备用页的 USA 页面筛选与旧钻取入口已在 M6 副本中清除。[M1 固定计划](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/b910c966ace096a7b970737e1e0260100275e9d3/workspaces/R1_Baseline/HANDOFF_PLAN.md) · [原模板筛选截图](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/b910c966ace096a7b970737e1e0260100275e9d3/workspaces/R1_Baseline/Evidence/11_Page8_USA_Drillthrough.png)

| 输入或成品 | SHA-256 |
| --- | --- |
| [M1 基线](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/b910c966ace096a7b970737e1e0260100275e9d3/workspaces/R1_Baseline/v0_Baseline_Inspected.pbix) | `721421d52963c9965e9343a10fd64f5e5cb25d579693ebbbca2409b613c0ec0b` |
| [M1 计划](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/b910c966ace096a7b970737e1e0260100275e9d3/workspaces/R1_Baseline/HANDOFF_PLAN.md) | `de56735718dde2a2640d33d2ed749e89cc56df271161b2bec0946f79178d1686` |
| [M1 模型冻结说明](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/b910c966ace096a7b970737e1e0260100275e9d3/workspaces/R1_Baseline/Model_Baseline_Freeze.md) | `a386a0ffc1fd40bab196d427e29bb7d1f9f98390920a7f5cc39c58593e73e4fc` |
| [M1 完整 CSV](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/b910c966ace096a7b970737e1e0260100275e9d3/workspaces/R1_Baseline/Baseline_Summary_Exports/TRANSACTIONS_full.csv) | `d8e6becdb9e66578f4493b6d19cc53b3e4619434289207fcc4bddbe50872ca56` |
| [M2 工作簿](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/f525e815ac090e09356561952ca2df3a45f93547/workspaces/R2_Reconciliation/Reconciliation_Workbook.xlsx) | `f14a21cedebfb9cf0f1700f5f404d8b706873e952ebd96f042545e80fd962272` |
| [M6 双页成品](v1_P7.pbix) | `493110decf5310d9d5a211ce5bd38e467a43d31ef4dc597c94a371fc0076f468` |

M6 在 Windows Power BI Desktop 2.160.1151.0 x64 重开与本批成品相同哈希的独立副本，逐项核对以下路径。

| 实测路径 | 预期范围 | 实际读数或交互 |
| --- | --- | --- |
| 首次进入第一页 | 两国全期采购。地理视觉固定全美全期 | 公司 49,008 笔、$6,876,303.63。前五占 10.39%。全美地理分母为 47,791 笔及 $6,626,319.15。[默认](Evidence/38_Procurement_Review.jpg) |
| 选 INT 或在圆环点 USA | 国家改变采购分析范围，州与城市保留全美全期 | INT 1,217 笔，前五 $51,531.62、占 20.61%。USA 前五 $713,645.70、占 10.77%。[INT](Evidence/40_International_Scope.jpg) · [USA](Evidence/49_USA_Country.jpg) |
| INT 下设四月日期后选航空 | 期间为 2018-04-01 至 2018-04-30，类别选择再缩小交易明细 | 21 笔 $4,188.69，前五占 83.36%。航空明细为 30675 与 31742，合计 $1,025.81。[日期](Evidence/42_April_INT.jpg) · [交易号](Evidence/43_Airline_Category_Trace.jpg) |
| 从该范围进入第二页、点 Airlines、再返回 | 公司两国两月比较。返回后保留首页切片器 | 公司四月 $407,623.65、六月 $260,943.34，净变动 −$146,680.31。六月航空 −$3,540.99。回首页仍为 INT 四月 83.36%。[公司比较](Evidence/44_Spending_Drivers.jpg) · [航空](Evidence/45_Airline_Credits.jpg) · [返回](Evidence/46_Return_April_INT.jpg) |
| 清除国家和日期后点 IL | 全国两项指标恢复。州选择仅筛城市 | 全期 10.39%。IL 24,773 笔，占全美笔数 51.84%、净额 38.24%。[重置](Evidence/47_Reset.jpg) · [IL 城市](Evidence/48_Illinois_Cities.jpg) |

**M6 本机 D3 验证通过。** 2026-12-03，M1 已在其分支正式采纳 D3 的两国范围。M1 本机打开同哈希副本时报错，设备端复测待完成。M6 从 GitHub 重新下载同一文件并在本机完成重放。[M1 固定回执](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/d0c48382e3c49a395cb16622c2d1fd7f39d8244c/workspaces/R1_Baseline/M1_D3_Receipt_M6_P7.md) · [本次证据与后续处置](P7_Joint_Review_Closeout.md)。集成后第二台 Windows 的范围和显示由 M8 核验。[模型记录](Evidence/P7_Model_Audit.json) · [交接安排](M6_Handoff_Plan.md) · [本批 SQL](../../handoff_logs/entries/20261202_1054_M6_merchant_concentration.sql)
