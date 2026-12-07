# M6 发起的 Problem 7 双页交接计划

**当前批次为全文件增强候选。** 请 M2、M7、M8 直接执行 [Integrated_Review/Handoff.md](Integrated_Review/Handoff.md)，以该计划同提交的 PBIX 及 SHA-256 锁定输入。交接覆盖新增五项审查功能和全文件视觉更新；旧版回执不自动覆盖本版。接收方在各自角色目录写回执及 SQL，经本人确认推送。

## 归档 · 12 月 7 日 v3 英文显示

**当前批次为 [v3_P7.pbix](v3_P7.pbix)**，输入、哈希、验收数值和接收文件位置见[英文画布验收与分工](P7_v3_English_Display_Receipt.md#handoff-through-the-repository)。M2 复算六组金额，M7 迁入英文分组列及标签，M8 在第二台 Windows 复点。请将回执及 SQL 直接写回各自角色分支。原有 v2 的增量复核继续有效。

## 归档 · 12 月 7 日 v2 交接

**2026-12-07 v2 交接记录。** 本次由 M6 使用 M8 已美化的八页候选制作 [v2_P7.pbix](v2_P7.pbix)。M2 已签收 v1。三位接收人直接在本角色分支回交固定文件及 SQL。[M2 增量复核](P7_v2_Review_and_Handoff.md#m2) · [M7 集成](P7_v2_Review_and_Handoff.md#m7) · [M8 跨机验收](P7_v2_Review_and_Handoff.md#m8)

## 归档 · 12 月 3 日交接

**原派单及 PBIX 的输入提交**为 [`c8b2b85647db8580573b1b7789fba8396110f2eb`](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/c8b2b85647db8580573b1b7789fba8396110f2eb/workspaces/R6_P7/M6_Handoff_Plan.md)。后文“同提交”均指该次交付。`role/M6` 的 [v1_P7.pbix](v1_P7.pbix) SHA-256 为 **`493110decf5310d9d5a211ce5bd38e467a43d31ef4dc597c94a371fc0076f468`**。本版将供应商集中度、交易明细和双向导航加到两张官方 P7 页中。M6 已完成本机验证。各项交回内容、测试环境、来源提交、输入哈希、预期及实测差异由接收人写入本人角色目录，再追加 SQL、运行仓库校验，经本人确认推送并回传固定链接。[本机测试及固定输入](README.md) · [本版截图和导出](Evidence/)

<a id="m1"></a>

## M1 · 登记两页国家及日期范围

- **输入与原因。** 对照 M1 冻结基线的 D3 与本批页面。原备用页含 USA 页面筛选，现用于两国的四月和六月固定比较。[M1 固定计划](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/b910c966ace096a7b970737e1e0260100275e9d3/workspaces/R1_Baseline/HANDOFF_PLAN.md) · [M6 的 D3 回执](M1_D3_Receipt.md)
- **核验。** 首页默认全期两国 49,008 笔、$6,876,303.63。设 INT 后为 1,217 笔、$249,984.48。首页州图和城市表固定全美全期。再设 2018 年四月，按按钮转第二页，查公司净变动 −$146,680.31。返回后首页应仍为 INT、四月、83.36%。[国际全期](Evidence/40_International_Scope.jpg) · [返回](Evidence/46_Return_April_INT.jpg)
- **交回。** 在 `role/M1` 的 `workspaces/R1_Baseline/` 附上 D3 的采纳、需补测或待决定及截图，给 M6，供 M7 引用。

<a id="m2"></a>

## M2 · 独立复算商户集中度与两种降幅分母

- **输入与原因。** 使用 M1 的逐笔 CSV、M2 工作簿和本版两页英文。工作簿已含两国和 21 个月基准。新商户排名需要按原始 `MERCHANT` 从逐笔数据另算。[M1 逐笔数据](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/b910c966ace096a7b970737e1e0260100275e9d3/workspaces/R1_Baseline/Baseline_Summary_Exports/TRANSACTIONS_full.csv) · [M2 固定工作簿](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/f525e815ac090e09356561952ca2df3a45f93547/workspaces/R2_Reconciliation/Reconciliation_Workbook.xlsx)
- **核验。** 按银行入账日、原商户名和带符号税前 `AMOUNT` 汇总。净额保留到分，按金额降序、同额按名称升序排前五。用同范围全部净额作分母，验证全期 10.39%、国际全期 20.61%、国际 2018 年四月 83.36%。核对后两组前五各涉及 23 笔、5 笔。核对 15923 的 $13,000.00。第二页独立复算前三类别 $138,388.40 占净降幅 94.35%、占所有减少额 59.34%，以及航空六月两笔贷记共 −$13,067.12。审阅两页英文的时段、分母和采购建议，记录需修改的具体句子。[商户范围](Evidence/Merchant_scope.csv) · [商户明细](Evidence/Merchant_top5.csv) · [公司变动](Evidence/Movement_Totals.csv) · [第一页](Evidence/38_Procurement_Review.jpg) · [第二页](Evidence/44_Spending_Drivers.jpg)
- **v1 回执已收到并采纳。** M2 从固定提交回交了数据与英文意见。v2 的固定商户比较和贷记调整另行发起增量复核。[M2 回执](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/387f582be4327d77772fe630a5c8daa32fc16de7/workspaces/R2_Reconciliation/M6_P7_Review_Receipt.md) · [本轮 M2 任务](P7_v2_Review_and_Handoff.md#m2)

<a id="m5"></a>

## M5 · 在独立副本复点，并回传 P6 供互审

- **输入与原因。** 本计划同提交的 PBIX 与 38–49 号截图。需独立确认常用屏幕缩放下能读完两页右栏、滚动排名并选到交易。[复现步骤](README.md)
- **核验。** 默认选择 UNITED AIRLINES 找到 15923，清除选择。用国家切片器选 INT，点 EURAIL 应见 5 笔 $17,217。设 2018-04-01 至 2018-04-30，点 AIRLINES，明细为 30675 与 31742。由按钮转第二页，点航空，六月为 40 笔正额及 2 笔贷记。返回仍为国际四月，重置后为 10.39%。再点 IL 检查城市。记录分辨率、缩放、按钮操作和任何截断。[交易示例](Evidence/39_United_Receipt.jpg) · [类别追查](Evidence/43_Airline_Category_Trace.jpg) · [航空收支](Evidence/45_Airline_Credits.jpg)
- **交回。** 在 `role/M5` 的 `workspaces/R5_P6/` 交 P7 复点截图与差异给 M6。另回传本人的 `v1_P6.pbix` 固定提交、哈希、散点图和英文。M6 将按至少 100 笔的门槛、70 个合格类别、至少两项有实数的发现与 P6 独立 600 词上限复核，结果给 M5、M2。

<a id="m7"></a>

## M7 · 迁移两页、模型依赖及页面导航

- **输入与原因。** 本计划同提交的 PBIX、两个 DAX 定义文件、十二组验证查询、模型比对和截图。M6 角色文件含完整 P7 模型依赖，保留原 M1 三个 Scatter 度量、日期层次、关系与分区。[三个商户度量](P7_Merchant_Measures.dax) · [六个变动度量及一个隐藏列](P7_Spend_Movement_Measures.dax) · [模型比对](Evidence/P7_Model_Audit.json)
- **模型。** 在本人目录保留来源、集成前备份与候选。在其他模型内重建时，先加入 `P7 category label` 隐藏显示列，再建九个度量。净额与百分比按相应 DAX 文件格式设置。保留原始交易类别和商户字段。若以本批副本为集成起点，核对现有定义，避免重复添加。
- **页面。** 保留两个官方页签的内部标识。`Problem 7 Dashboard 1` 为 `ReportSectionfc0ac0182030085537c9`，`Problem 7 Dashboard 2` 为 `ReportSectionb4e3653376e3c5a40e23`。首页应有 11 个数据视觉、2 个切片器及 1 个导航按钮，第二页为 6 个数据视觉及 1 个导航按钮。复制后把按钮目的地绑定到候选中的相应页，确认两页英文右栏完整可读。
- **交互。** 首页国家和日期更新指标、商户排名、交易明细、国家与类别分布及财年趋势。商户或类别点选仅追查交易明细，州图仅筛城市，两个美国地理视觉固定全期。进入第二页仍使用全公司两月基准。瀑布和类别选择筛底部收支明细。返回后保留首页的国家和日期。重复 M5 的查账路径，再运行验证查询、核对金额及页签。[实测返回](Evidence/46_Return_April_INT.jpg) · [十二组查询](P7_Verification.dax)
- **交回。** 在 `role/M7` 的 `workspaces/R7_Integration/` 提交候选哈希、两页映射、模型定义清单、截图及差异给 M6。候选固定提交及哈希交 M8。M1、M2、M5 可并行复核，后续采纳情况由 M6 回传。

<a id="m8"></a>

## M8 · 用第二台 Windows 验收集成候选

- **输入与原因。** 取 M7 后续发布的候选固定提交、哈希、页面映射与本计划同批截图。跨机验收覆盖最终集成文件。
- **核验。** 依 U01–U12 记录。P7 单独检查默认 10.39%、INT 20.61%、INT 四月 83.36%、交易号 15923、双向按钮和重置。检查两页公司基准及右栏完整显示，按仓库文本框计数两页角色源文件合计 333 词。用净降额 $146,680.31、航空六月净额 −$3,540.99 核对第二页。在另一台 Windows 记录 Desktop 版本、设备、缩放及差异。[默认与明细](Evidence/38_Procurement_Review.jpg) · [跨页返回](Evidence/46_Return_April_INT.jpg) · [公司比较](Evidence/44_Spending_Drivers.jpg)
- **交回。** 在 `role/M8` 的 `workspaces/R8_UAT/` 将逐项结果、证据、候选哈希给 M7 与组长。涉及 P7 的差异由 M7 回 M6。

## M6 收尾

2026-12-03，M1 采纳 D3，其本机打开失败需补测。M5 已交 P7 复点和 P6 源文件，M6 已完成 P6 互审。该日尚待 M2 的 v1 复核，现已收件。M7 可按固定哈希迁移 P7，随后回传候选给 M6、M8。[联审结案与 M7 输入](P7_Joint_Review_Closeout.md#m7) · [M6 回交 P6 互审](M5_P6_Review_Receipt.md) · [原版开发日志](../../handoff_logs/entries/20261202_1054_M6_merchant_concentration.sql)
