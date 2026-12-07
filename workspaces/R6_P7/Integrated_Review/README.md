# 全文件视觉与审查功能更新 · M6 交付候选

**打开 [GroupNo_dataanalytics_Enhanced_Candidate.pbix](GroupNo_dataanalytics_Enhanced_Candidate.pbix)。** 本次按成员授权覆盖 Problems 1–7，并新增 Review queue 与隐藏的 Case evidence。正式 P7 两页仍为左图右文。文件在 M6 的独立目录制作，交给 M7 决定最终集成，M8 做另一台 Windows 验收。

2026-12-07 本机测试完成；M2 独立复核、M7 接收及 M8 跨机验收尚待回执。文件名中的 GroupNo 是占位符，由 M7/组长按已确认组号及提交规范确定最终文件名。

| 文件身份 | 值 |
| --- | --- |
| 发布分支 | `role/M6` |
| 来源版本 | M6 `33e8261db317312dad9b726e640865de997249be` 中的 v3_P7.pbix |
| 本候选大小 | 2,300,662 bytes |
| 本候选 SHA-256 | `2bb50cc77527f174882f82aef16d9760c9e175a397a607beb191896ddb9ede76` |
| 模型 DataModel SHA-256 | `7d378ae53bb76540f20b8b2470f727f56935d08504733380fca84e37b97cd81b` |
| 输入/计划提交 | 本说明、PBIX、证据与交接计划所在的同一提交；接收人记录该固定提交 |

[使用与验收记录](Validation_and_Methods.md) · [M2/M7/M8 执行清单](Handoff.md) · [截图与证据清单](Evidence/capture_manifest.json)

## 本轮可见变化

| 页面 | 调整与用途 | 实际画布 |
| --- | --- | --- |
| Problem 1 | 核心指标、21 个月趋势与国家环形图，统一入口 | [截图](Evidence/01_Overview.png) |
| Problem 2 | 保留全部 220 类金额表，增加按净额排序的横条图 | [截图](Evidence/02_Category_Spend.png) |
| Problem 3 | 全部类别的笔数、净额、均额与笔数排序图；缩短列名 | [截图](Evidence/03_Frequency.png) |
| Problem 4 | 原航空退款问题与员工交易追查；统一标题、表头和说明 | [截图](Evidence/04_Refunds.png) |
| Problem 5 | 保留正式题目固定 $50,000 年度门槛；增加超额比较 | [截图](Evidence/05_Annual_Limit.png) |
| Problem 6 | 保留至少 100 笔的 70 类散点和英文分析；补充帮助说明 | [截图](Evidence/06_Scatter.png) |
| P7 Dashboard 1 | 日期双滑块 + 全部 21 个月的批次趋势；商户排名改为横条图，保留凭证与城市两张明细表 | [截图](Evidence/07_Procurement.png) |
| P7 Dashboard 2 | 紧凑瀑布与正额/贷记对照并列；下方保留完整类别变动表、两月笔数金额和贷记凭证线索 | [截图](Evidence/08_Spending_Drivers.png) |
| Review queue | 规则模拟、四种审查视角、逐笔原因与核查顺序、可导出交接单 | [截图](Evidence/09_Review_Queue.png) |
| Case evidence | 从所选交易钻取原始入账、疑似重复的其他交易或退款候选及差额/间隔 | [截图](Evidence/10_Case_Evidence.png) |

## 五项新增功能

采用 [M2 五项建议的固定版本](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/478c0427a48a431e815708a734b2c7131f126cbe/workspaces/R2_Reconciliation/Innovation_Feature_Recommendations.md)。

1. **统一审查清单。** 默认 $2,500 门槛下有 4,848 个不同交易号；可切换全部信号、疑似重复、贷记或超门槛。每行给出原因和人工核查顺序。
2. **疑似重复。** 同员工、同入账日、同账单商户、同一正金额形成候选组，共 1,241 组/3,862 笔。选 33874 后可查看 33875 与 33876。相同金额可能对应不同订单，不能直接认定重复付款。
3. **退款候选。** 为 898 笔贷记查找同员工与商户、前 1–365 日、足以覆盖该贷记的正额。展示候选数、建议原交易号、日期间隔与未抵销余额；缺少退款关联号，因此仅供调票核实。
4. **门槛模拟。** $500–$10,000、每档 $500。默认 $2,500 对应 88 笔、53 位员工、$369,834.50；改为 $5,000 对应 15 笔、15 位员工、$117,077.35。规则使用严格大于。此处是逐笔模拟，P5 的正式年度 $50,000 规则保持独立。
5. **交接导出。** 选一笔清单，下面给出交易号、原因、需索取材料与下一步。通过视觉右上角 More options 导出 CSV。[已实际导出的 33874 交接单](Evidence/Native/handoff_33874.csv)。离线文件不支持把责任人、处理状态或结案写回数据源。

## 建议演示顺序

- 进入 P7 Dashboard 1，拖动日期两端滑块或点选一个月份；查看范围金额、商户排名、凭证与国家占比同步变化。重复点击月份可清除选择。标明 full-period 的美国州/城市与 April/Other 20 months 比较保留固定口径。
- 进入 P7 Dashboard 2，点 Airlines，比较四月与六月的正额和贷记。公司总变化卡保持基准，相关入账细节随类别变化。清除选择再看所有类别。
- 进入 Review queue，调节门槛，切换 Potential duplicates 或 Credits；选中一行，再用 Open case evidence 钻取。隐藏辅助页通过此入口使用。
- 在 Case evidence 对照原交易和候选，再返回审查清单导出交接单。Desktop 编辑视图中，先选中按钮，再按 `Ctrl+Enter` 执行动作；阅读视图按正常按钮方式操作。

所有 **83 个画布对象**均配置英文帮助：图表、表格与切片器通过视觉标题区的 **?** 查看解释；按钮有英文悬浮提示，数据点保留原生数值提示。重要含义同时写在标题/文字中：深蓝表示核心基准，青绿表示分析与可操作项，赭红表示贷记/下降，琥珀表示审查规则与交接。P6 保留题目所需的低值黄、高值红渐变。

**语言范围。** 自行设计的标题、标签、合计、帮助与分析均为英文。Power BI 应用菜单、日期输入格式和系统操作提示仍由查看者的界面语言/区域设置决定。

## 教程与评分要求的落实

读取用户指定“Dashboard最新教程修改”目录内 7 份 PBIX 的报告布局与视觉配置，包括 Timeline、UltimateWaterfall、筛选、格式、编辑交互、钻取及 Bullet Chart 示例。[文件哈希及读取方法](Evidence/tutorial_sources.json)。采用其中的时间筛选、视觉层次、交互和钻取思路；交付采用 Power BI 原生对象，无需安装示例中的第三方可视化。未将“读取示例配置”记为看完教学视频。

批判性分析保留三个可验证区分：单月集中与其他月份是否持续；笔数份额与净额份额对应不同抽样目的；净额下降需要区分正额减少和退款抵销。新增审查功能进一步呈现规则假设、缺失凭证及人工核查动作。具体测试见 [Validation_and_Methods.md](Validation_and_Methods.md)。

原始 49,008 笔/11 个字段、20 个既有度量与原有关系、分区均已核对。正式八页内部标识保留，P1–P6 原答案视觉的查询与筛选保持原义。P6 文本框 245 词；P7 双页及两张辅助页合计 **582/600 词**。依据 [作业指南](<../../../Assignment_3/Group Project Assignment 3 - MS POWER BI.pdf>) 与 [评分细则](<../../../Assignment_3/Grading Rubrics Assignment 3 - MS POWER BI.pdf>) 执行，不将设计改进等同于评分承诺。
