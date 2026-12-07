# Problem 7 v2 · 设计、复核与交接

**M6 当前交付为本计划同一提交的 [v2_P7.pbix](v2_P7.pbix)**，SHA-256 为 `6cc6be2f91cfee5c89ac43ab45a8fbef640dd131d5e669d030138a618f2cb7b6`。打开文件后选第 7 页 *Problem 7 Dashboard 1* 或第 8 页 *Problem 7 Dashboard 2*。本版以 M8 已美化的八页候选为底稿，便于 M7 保留此前验过的其他页面。M7 负责确定最终提交文件。[采购页实图](Evidence/58_v2_Procurement.jpg) · [变动页实图](Evidence/59_v2_Spending.jpg)

## 两个发现及其复核方法

| 与采购决策有关的问题 | 页面上的证据 | 结论与下一步 |
| --- | --- | --- |
| 四月的国际供应商集中度能延续多久？ | 以 2018 年 4 月国际账单商户净额选出前五。该月 21 笔，其中五家各一笔，共 $3,491.53 / $4,188.69，等于 83.36%。保持五个原商户名不变，合并其余 20 个入账月，只有两家再出现，五笔共 $3,189.09 / $245,795.79，等于 1.30%。 | 四月五张凭证值得优先抽查。单月占比不足以支持长期集中采购或议价结论。页顶随筛选重排商户，页底两卡固定这五家，读者可同时观察两种口径。 |
| 公司的降幅有多少来自两笔航空贷记？ | 公司四月至六月净支出减少 $146,680.31（35.98%）。只排除六月航空贷记 36198（−$13,000）和 36908（−$67.12），原生卡重算降幅为 $133,613.19（32.78%）。类别表可追查航空收费和贷记。 | 即使调整两笔贷记，降幅仍存在。全期金额筛查找到 United Airlines 的 +$13,000 和 −$13,000，两笔均列员工 30、商户城市 Houston，相隔 259 天。需机票及退款通知核实是否关联；确认节约还需核对购买量和采购目的。 |

金额使用银行入账日和带符号的税前美元。相同商户用账单原名称识别。第一页州、市份额使用全美全期分母。第二页 94.35% 的分母是公司净降幅，59.34% 的分母是所有下降类别的降额合计。月度比较取同年四月和六月两个端点。[89 条可复核记录](Evidence/P7_v2_decision_checks.csv) · [原始两笔六月贷记](Evidence/June_Airline_Credits.csv)

课程评分关注图表可读性、上下钻取和有数据支持的额外解释。两页保留右栏原坐标。深色卡突出主要指标，浅底卡区分比较口径。第一张从商户到交易、从州到城市；第二张从公司瀑布到类别、收费和贷记，再到逐笔凭证。正文两栏各 177 词。全部 P7 文本框含标题共 378 词（192 + 186），限额为 600。[官方评分表](<../../Assignment_3/Grading Rubrics Assignment 3 - MS POWER BI.pdf>)

## 固定输入与验收范围

- **M1 数据。** 固定逐笔 CSV 共有 49,008 笔、11 个原字段，SHA-256 为 `d8e6becdb9e66578f4493b6d19cc53b3e4619434289207fcc4bddbe50872ca56`。复算程序校验来源哈希后按分币重算并比对本批 CSV。[M1 逐笔源数据](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/b910c966ace096a7b970737e1e0260100275e9d3/workspaces/R1_Baseline/Baseline_Summary_Exports/TRANSACTIONS_full.csv)
- **M2 已签收 v1。** 回执 SHA-256 为 `acee8c78b9b506d35af9473e9ba52c241d848bdb7d2bd3e379c67bb4bfbcbaf0`。M2 采纳此前的集中度、降幅分母和英文；本版明示国际四月有 21 笔。此次新增的两种比较另列复核事项。[M2 回执](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/387f582be4327d77772fe630a5c8daa32fc16de7/workspaces/R2_Reconciliation/M6_P7_Review_Receipt.md)
- **M7 和 M8 输入。** M7 已集成八页，M8 的美化候选 SHA-256 为 `40b53f9f33bb2cfacfcf4c5cf9e2c4213e20f6178a04cdd6c97dc4bacf057c9e`。在 v2 中，P7 页目录以外的 35 个包条目逐字节相同，含 P1–P6、启动页设置及模型。模型 SHA-256 为 `5028e97884e666e018143851f148b8422f19079e2171c192dd9cb2fd24c7b5f4`。[M7 集成回执](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/ee32e6acda8305007d503813802e07a040e59766/workspaces/R7_Integration/M7_Full_Integration_Receipt.md) · [M8 美化底稿](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/ac8a36f508a2b4fbeba47791eb013cac273efca0/workspaces/R8_UAT/Polished_Candidate/GroupNo_dataanalytics_Polished_Candidate.pbix)

在仓库根目录运行以下命令。若需重建，可用本目录 `build_p7_v2.py --output <新文件.pbix>` 从固定 M8 提交生成独立副本。仓库校验脚本现能读取旧式布局与 M7/M8 使用的原生分页面布局，沿用禁地图、P6 门槛与文字限额等检查。[M3 已发布的原生布局读取实现](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/d95d82ca4917ce37e441d7decb133b185d67a0ca/scripts/verify_cw3_repo.py)

```text
python -B -X utf8 workspaces/R6_P7/reconcile_p7_v2.py --check
python -B -X utf8 workspaces/R6_P7/verify_p7_v2.py
python -B -X utf8 handoff_logs/query_logs.py --check --summary
python -B -X utf8 scripts/verify_cw3_repo.py --strict-warnings --pbix workspaces/R6_P7/v2_P7.pbix
```

## M6 本机 Power BI Desktop 实测

从同一 SHA-256 的副本打开 Power BI Desktop 2.160.1233.0（Windows，画布 153%）。以下数值直接取自报表。

两页原生画布均为 1280 × 720。按 PBIX 中 20 个和 11 个视觉对象的实际位置，用 Better Design 核对间距，未发现间距问题。本机截图显示右栏末句都完整可见。按文件内的前景与背景色计算，正文对比度为 11.57∶1，文字框、视觉标题和指标卡中实测最低为 5.61∶1。用文字和正负号区分支出增减。截图中“总计”“其他”等 Power BI 内置标签跟随本机界面语言；M8 复测时可按相同数值比对。

| 操作 | 实际结果 | 截图 |
| --- | --- | --- |
| 打开采购页，选 Illinois（IL） | 默认全期 49,008 笔，前五占 10.39%。选 IL 后，城市表合计 24,773 笔，净额 $2,533,820.88，占全美笔数 51.84%、净额 38.24%。 | [默认](Evidence/58_v2_Procurement.jpg) · [州到城市](Evidence/60_v2_Illinois.jpg) |
| 选国际 INT，再设为 2018 年 4 月 1–30 日 | 全期国际为 1,217 笔、前五占 20.61%。四月为 21 笔、83.36%。页底同五家商户的两个固定值保持 83.36% 和 1.30%。 | [国际全期](Evidence/61_v2_International.jpg) · [国际四月](Evidence/62_v2_April_INT.jpg) |
| 点 UNITED RENTALS 追查单笔 | 明细显示交易 30340，入账日 2018-04-04，税前净额 $1,711.96。 | [商户到凭证](Evidence/63_v2_Merchant_Trace.jpg) |
| 转到支出页，选择 AIRLINES | 公司实际变动为 −$146,680.31；剔除两笔贷记后为 −$133,613.19。航空六月的 40 笔正向收费和 2 笔贷记合为 −$3,540.99。全期凭证对照保留两行。 | [公司全貌](Evidence/59_v2_Spending.jpg) · [航空拆分](Evidence/64_v2_Airline_Credits.jpg) |
| 选中页内导航按钮并按 Ctrl+Enter 往返 | 两个方向都到达指定页。返回采购页后仍为 INT、四月、21 笔和 83.36%。 | [返回时的筛选状态](Evidence/65_v2_Return_April.jpg) |

M6 本机对表内项目记为 `PASS`。M2 对 v2 新增比较的独立回执、M7 对 v2 的集成回执、M8 在另一台 Windows 上对新候选及 Ctrl+鼠标点击的复测均待回交。

## 接收方在仓库内回交

三位接收人取**本计划所在提交**的 PBIX、CSV 和桌面实图。回执写明输入提交与 SHA-256、实测方法、预期与实测、差异、未测范围及下一位接收人，按 AGENTS.md 追加本人 SQL。M6 根据接收方提交更新处置。

<a id="m2"></a>

### M2 · 增量复核

按 M1 固定 CSV 先排四月国际商户，再用同五个账单名核对其余 20 个月的分子、分母、出现商户及笔数。只剔除两条指定六月贷记重算公司变动，按号核对 259 天、商户和员工。审阅两栏对采购依赖、实际节约及凭证关联的措辞。请在 `role/M2` 的 `workspaces/R2_Reconciliation/M6_P7_v2_Review_Receipt.md` 附复算表、差异和英文意见，交 M6，供 M7、M8 查阅。

<a id="m7"></a>

### M7 · 在独立候选中集成

先比对候选和上列 M8 基线。若采用同一底稿，可复制本批八页文件到 `workspaces/R7_Integration/` 作为新候选；若候选已更新，先留存备份，仅迁入两个 P7 页的定义、视觉、交互及双向导航，保留较新的其他页面。原模型已含本批所用度量。重开检查第 1 页为启动页，P6 散点门槛仍为 100；在 P7 实测国家、日期、州、市和航空类别。请在 `role/M7` 的 `workspaces/R7_Integration/M6_P7_v2_Integration_Receipt.md` 写入候选固定提交、SHA-256、页映射及截图，交 M6、M8。

<a id="m8"></a>

### M8 · 跨机终验

在另一台 Windows 从 M7 回传的固定提交下载**候选副本**，复验 U08、U10、U11。先看默认和 INT 四月，再点 IL 核对 24,773 笔、51.84%、38.24%。使用 Desktop 编辑模式的 Ctrl+鼠标点击完成双向导航，并确认返回后保留原国家及日期。选航空后两张公司比较卡应分别为 −$146,680.31、−$133,613.19，凭证表仍有两行。检查右栏末句、颜色以外的正负提示及单月小样本解释。请在 `role/M8` 的 `workspaces/R8_UAT/M6_P7_v2_UAT_Receipt.md` 列入实际 Desktop 版本、屏幕缩放、新截图与未测项，交 M7、M6。[上一候选的 UAT 范围](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/ac8a36f508a2b4fbeba47791eb013cac273efca0/workspaces/R8_UAT/M8_PostUAT_Remaining_Optimizations.md)
