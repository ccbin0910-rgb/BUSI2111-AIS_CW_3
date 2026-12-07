# Problem 7 联审处置与成员六冻结版

**12 月 7 日收尾。** M2 已采纳 v1 的数字及两页英文；M7 已集成原双页，M8 已验过其候选。M1 后续在本机打开集成候选并复核 D3。下文按日期保留 v1 历史，v2 收件及验收独立记录。[M2 回执](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/387f582be4327d77772fe630a5c8daa32fc16de7/workspaces/R2_Reconciliation/M6_P7_Review_Receipt.md) · [M7 完整集成](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/ee32e6acda8305007d503813802e07a040e59766/workspaces/R7_Integration/M7_Full_Integration_Receipt.md) · [M8 候选验收](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/ac8a36f508a2b4fbeba47791eb013cac273efca0/workspaces/R8_UAT/M8_PostUAT_Remaining_Optimizations.md) · [M1 候选复测](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/522331b99b05e12d9a75931612c7c4b0ff04c620/workspaces/R1_Baseline/M1_M7_Desktop_Receipt.md) · [v2 当前交接](P7_v2_Review_and_Handoff.md)

## 归档 · 12 月 3 日冻结源

2026-12-03，M6 交付双页 P7 供 M7 集成。**固定源文件为 `c8b2b85647db8580573b1b7789fba8396110f2eb` 的 `v1_P7.pbix`，SHA-256 为 `493110decf5310d9d5a211ce5bd38e467a43d31ef4dc597c94a371fc0076f468`。** M1 已采纳两页国家范围，M5 已回交桌面复点，M2 的 v1 回执已于 12 月 7 日核收。M7 现在可使用此固定源文件，M8 按 M7 回传的候选另行验收。[下载 P7 固定源文件][p7] · [原交接计划][plan] · [M8 催办清单][request]

## 收到的决定与证据

| 接收人及事项 | M6 处置 | 依据及对集成的影响 |
| --- | --- | --- |
| M1 · D3 国家范围 | **采纳** | 首页默认两国，国家及日期筛选采购数据，州图与城市表各自固定全美全期。第二页固定比较两国 2018 年四月、六月。M1 按逐笔基线核对 49,008 行 × 11 个原字段，三个原 `Scatter*`、ID 不汇总、`TAX` 两位小数均保留。M7 应保留两页空的页面级筛选。[M1 回执][m1] |
| M1 · 在其设备重开 | **需补测** | M1 打开同哈希副本时显示“文件已损坏，或是使用无法识别的 Power BI Desktop 版本创建的”。M1 未记录可读取的版本号，原因待查。其目录里七张 `M6_` 图片与本组先前截图逐字节一致。M1 自有证据为打开失败画面。M1 后续在能读取该文件的 Desktop 记录版本并重放；收到 M7 候选后另作基线抽查。[M1 自有报错截图][m1error] · [M1 SQL][m1sql] |
| M5 · P7 查账、导航、重置及右栏 | **采纳** | M5 回执记录本人在 Desktop 复点，核对 UNITED AIRLINES 交易 15923 的 $13,000，INT 的 EURAIL 5 笔 $17,217，国际四月航空 30675、31742 合计 $1,025.81，六月航空收支，返回、重置与 IL 城市联动。两页右栏在 M5 所用缩放下可读。回执沿用 M6 的截图 38–49，未列 M5 设备分辨率、缩放值或新截图。M6 的本次重放见下表。[M5 回执][m5] · [M5 SQL][m5sql] |
| M2 · v1 商户与降幅分母、两页英文 | **采纳** | M2 固定回执确认三个范围、净降幅与总下降双分母及航空贷记。v2 已采用其国际四月措辞建议。[正式回执](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/387f582be4327d77772fe630a5c8daa32fc16de7/workspaces/R2_Reconciliation/M6_P7_Review_Receipt.md) |
| M5 → M6 · P6 互审 | **采纳数字与英文，候选版面需补测** | M6 重开 P6，70 类与基线逐类相符。在独立副本重排后，原文 245 词、12pt 可以一屏读完。M7 可按回执坐标实施，并交 M8 验收。[P6 正式互审回执](M5_P6_Review_Receipt.md) |

**M6 对 M5 记录中两处数值的判读。** 两页右栏逐页为 152 和 160 词，共 **312 词**。计入两页页眉后逐页为 162 和 171 词，共 **333 词**，均在 P7 的 600 词限额内。六月航空有 **40 笔正额 $9,526.13，2 笔贷记 −$13,067.12**，带符号合计 **−$3,540.99**。M5 的实测表正确，SQL 对正额和贷记的计数方向写反。候选据此验收。[六月航空实测](Evidence/56_P7_M6_GitHub_Company_Comparison.jpg) · [六月两笔贷记](Evidence/June_Airline_Credits.csv) · [逐月收支构成](Evidence/Posting_Drivers.csv)

## M6 从 GitHub 固定下载后的复测

GitHub 下载件为 1,530,623 字节，SHA-256 与上文一致。ZIP 所有条目通过 CRC 核对，嵌入 `DataModel` 的 SHA-256 为 `c46c48b37ebcd20f00dbdcc826906e33897a3f87e53c66bbefcd923b1226d868`，与模型审计一致。M6 在 Windows Power BI Desktop 2.160.1151.0 x64 打开隔离下载件并实际点选。显示器 2560×1440，最大化窗口 2560×1392，报表缩放 153%。[模型审计][audit]

| 同一次 Desktop 重放 | 实际读数与证据 |
| --- | --- |
| 全公司全期，随后选 INT | 全公司 49,008 笔、$6,876,303.63，前五占 10.39%。只选 INT 后为 1,217 笔、$249,984.48，前五占 20.61%。[本次重开](Evidence/54_P7_M6_GitHub_Reopen.jpg) · [同版本 INT 基准](Evidence/40_International_Scope.jpg) |
| INT，2018-04-01 至 2018-04-30，点 AIRLINES | 21 笔、$4,188.69，前五 $3,491.53，占 83.36%。类别联动显示交易 30675（$802.76）、31742（$223.05），共 $1,025.81。[本次类别追查](Evidence/55_P7_M6_GitHub_April_Airlines.jpg) |
| 按钮前往第二页，点 AIRLINES | 公司四月 $407,623.65、六月 $260,943.34，净变动 −$146,680.31。点航空后可区分六月 40 笔正额和 2 笔贷记。[本次公司与航空比较](Evidence/56_P7_M6_GitHub_Company_Comparison.jpg) |
| 按钮返回首页 | 国家 INT、四月完整起止日、21 笔及 83.36% 都保留。[本次返回](Evidence/57_P7_M6_GitHub_Return.jpg) |

对 `c8b2b85` 重跑 P7 校验器，12 份 DAX 结果、66 组范围、330 条前五明细、3 个边界日期及两页词数均通过。第二页前三类的 $138,388.40 分别除以净降幅 $146,680.31、所有下降类别的降幅之和 $233,202.27，得到 **94.35%**、**59.34%**。两页英文原文已分别说明分母。M1 的本机打开问题仍需其设备或另一台 Windows 上的独立证据。[核对脚本](verify_p7.py) · [类别变动合计](Evidence/Movement_Totals.csv)

## 固定回执的文件校验

| 已核 Git 对象 | SHA-256 |
| --- | --- |
| [M1 D3 回执][m1]（`d0c4838`，`79d54ae` 中内容相同） | `c3e286e1b58770f90f1896344489bde76cfd3e476b2743b54bae38e6859ceb7c` |
| [M1 本机弹窗截图][m1error] | `d149171e799ad6ddd9128c720d11660f3efa1b42a057cded942b34d739b1a824` |
| [M1 追加 SQL][m1sql] | `2b11f270b1f19bc5a56608020f4bc7641cbd928c0bc398fe2d87a149752f540d` |
| [M5 P7 复点回执][m5]（`ecf08ee`，`1921283` 中内容相同） | `f23f33963cdc24471d800cec124df4e0be2fd3978c804e9c80cda1b4ad6cb328` |
| [M5 追加 SQL][m5sql] | `0d7920403635eab6c928bb5195d85e2c678bf4af868e9624e0e0468c282e223c` |

<a id="m7"></a>

## 给 M7 的集成输入

在 `role/M7` 的独立副本中导入固定 P7 两页。先核源文件哈希，保留候选备份，再迁移 [隐藏类别列与六个变动度量](P7_Spend_Movement_Measures.dax) 及 [三个商户度量](P7_Merchant_Measures.dax)。保留 M1 三个原度量。采购页 ID 为 `ReportSectionfc0ac0182030085537c9`，变动页 ID 为 `ReportSectionb4e3653376e3c5a40e23`。重绑双向按钮，复点本表四步及重置后的 10.39%。两页均应保留两国范围，首页的州图和城市表各自固定 USA 全期。[原计划 M7 节][m7plan] · [P7 固定源文件][p7]

请将候选固定提交、PBIX 的 SHA-256、两页映射及往返截图从 `workspaces/R7_Integration/` 回给 M6，并交 M8。M8 的 U08（P7 交互）、U10（文字与数字）、U11（另一台 Windows 重开）须以这份集成候选实际测试。M8 本次清单所据的 M7 阶段候选仅含 P1–P3，上述三项在该版检查表均为 `NOT_RUN`。[M7 阶段版本][m7stage] · [M8 检查表][uat] · [本轮 M6 日志](../../handoff_logs/entries/20261203_1414_M6_p7_joint_review.sql)

<a id="m2-followup"></a>

## M2 的 v1 独立复核已收件

**2026-12-07 已收件并采纳。** M2 在 `387f582be4327d77772fe630a5c8daa32fc16de7` 提交的回执 SHA-256 为 `acee8c78b9b506d35af9473e9ba52c241d848bdb7d2bd3e379c67bb4bfbcbaf0`。下表保留当时催办记录。v2 新增事项见最新交接。[M2 固定回执](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/387f582be4327d77772fe630a5c8daa32fc16de7/workspaces/R2_Reconciliation/M6_P7_Review_Receipt.md) · [v2 交接](P7_v2_Review_and_Handoff.md#m2)

**M6 核验于 2026-12-03 14:26（北京时间）。** 远端 `role/M2` 指向 `953cfbdc7cebc5afe103d91eb428672c1fe477a1`。该提交有早期 P6/P7 英文草稿、对账工作簿和针对 M3 的回执。角色目录及 M2 交接 SQL 中均未见对本版 P7（`c8b2b85`）的独立复核结论。当时登记为**待回执**，责任人为 M2，接收人为 M6，M7 和 M8 可直接从仓库跟进。[已核对的 M2 目录][m2tree] · [M6 本次登记](../../handoff_logs/entries/20261203_1426_M6_m2_p7_receipt_pending.sql)

| 交接环节 | 仓库中的执行与验收依据 |
| --- | --- |
| M2 复核 | 按固定输入核对三个范围的前五商户占比（10.39%、20.61%、83.36%），其中国际全期前五合计 23 笔、国际四月前五合计 5 笔。复算交易 15923 的 $13,000.00、前三类下降额占净降幅的 94.35% 和占所有下降类别降幅的 59.34%，以及六月航空两笔贷记合计 −$13,067.12。审阅两页英文的时段、分母、采购建议和合计 600 词上限。[固定计划、数据与核验口径][m2plan] |
| M2 交回 | 在 `role/M2` 发布 `workspaces/R2_Reconciliation/M6_P7_Review_Receipt.md`，列明输入提交与 SHA-256、实际方法、实算值、差异和未测项。英文注明可采纳或列出需改原句。追加本角色 SQL，校验后按组规推送。该文件所在的固定提交即为交回依据。 |
| M6 收件，M7、M8 查阅 | M6 刷新 `origin/role/M2`，从含该回执的固定提交核对文件哈希，并在本节补记回执链接、采纳或补测结论。M7 可继续集成现有冻结版。若复核导致改版，M6 将在此发布新文件链接与哈希，供 M7 更新候选、M8 核验。[P7 冻结源文件][p7] |

[p7]: https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/c8b2b85647db8580573b1b7789fba8396110f2eb/workspaces/R6_P7/v1_P7.pbix
[plan]: https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/c8b2b85647db8580573b1b7789fba8396110f2eb/workspaces/R6_P7/M6_Handoff_Plan.md
[m2plan]: https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/c8b2b85647db8580573b1b7789fba8396110f2eb/workspaces/R6_P7/M6_Handoff_Plan.md#m2
[m7plan]: https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/c8b2b85647db8580573b1b7789fba8396110f2eb/workspaces/R6_P7/M6_Handoff_Plan.md#m7
[audit]: https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/c8b2b85647db8580573b1b7789fba8396110f2eb/workspaces/R6_P7/Evidence/P7_Model_Audit.json
[request]: https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/891a9b20596555a10ada5fedf6dedf75c5440eea/workspaces/R8_UAT/M8_阻塞催办清单_待各成员完成项.md
[m1]: https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/d0c48382e3c49a395cb16622c2d1fd7f39d8244c/workspaces/R1_Baseline/M1_D3_Receipt_M6_P7.md
[m1error]: https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/d0c48382e3c49a395cb16622c2d1fd7f39d8244c/workspaces/R1_Baseline/Evidence/14_M6_PBIX_OpenFailure_20261203.png
[m1sql]: https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/d0c48382e3c49a395cb16622c2d1fd7f39d8244c/handoff_logs/entries/20261203_1344_M1_M6_D3_receipt.sql
[m5]: https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/ecf08ee869af344125ae5ea6df2f9d8174b3f88f/workspaces/R5_P6/M5_P7_Review_Receipt.md
[m5sql]: https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/ecf08ee869af344125ae5ea6df2f9d8174b3f88f/handoff_logs/entries/20261203_1330_M5_p7_mutual_review.sql
[m2tree]: https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/tree/953cfbdc7cebc5afe103d91eb428672c1fe477a1/workspaces/R2_Reconciliation
[m7stage]: https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/tree/f3789d21a3a515e7fdb78e7f12f1f62951955bb3/workspaces/R7_Integration
[uat]: https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/891a9b20596555a10ada5fedf6dedf75c5440eea/workspaces/R8_UAT/M8_UAT_Checklist_U01_U12.md
