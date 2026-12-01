# 八人分工 SOP 与 AI 辅助手册（Power BI 版）

版本：2026-12-01 R3。面向首次使用 MS Power BI 的组员；本手册是执行与交接说明，不保证固定工时或成绩。八位成员按 [AGENTS.md](AGENTS.md) 使用 `role/M1`–`role/M8` 固定分支与独立目录，AI 仅协助对应成员。设备预设为 **`1 macOS + 7 Windows`**（`Member 2` 为 **macOS**，其余 `Member 1, 3–8` 为 **Windows**）；若小组实际设备分布不同，由组长按“不改字段名与度量值口径”的原则调配人员。统一以 [02 Power BI 技术蓝图](02_最终版PowerBI架构蓝图与技术规范.md) 的页面命名、字段汇总规则及度量值 `M01`–`M11` 为准；当前角色编号尚未绑定真实同学姓名，D5 待确认。

当前输入以[M1 基线与桌面证据](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/94081a527e810a0236cf5873dcca6a48bc20de00/workspaces/R1_Baseline/Model_Baseline_Freeze.md)（`role/M1@94081a5`）为准。M1 的 D1–D3 已有数据和部分桌面证据。使用税前 AMOUNT、精确类别 AIRLINES 及实际国家值 USA/INT。下方操作用于复现、签收及补测。M1 的状态为 PARTIAL，M2、M6、M8 仍需分别交回证据。以下核数使用 PBIX 内嵌缓存。重新计算视觉时保留原作者 Excel 来源设置，避免触发指向原机路径的外部数据刷新。

## 0. 一页交接清单

| 角色 | OS 环境 | 收到什么 | 做什么 / 交什么 | 如何验收 | 独立复核人 | 卡住找谁 |
|---|---|---|---|---|---|---|
| `Member 1`（角色 1） | `Windows` | [起始 `.pbix`](<Assignment_3/Group Project Assignment 3 - POWER BI FILE.pbix>)、[00](00_先读我_总览与待核实清单.md)、[02](02_最终版PowerBI架构蓝图与技术规范.md) | 检查二进制 `DataModel` 解决 `D1`–`D3`；设 `EMPID`/`T#`/`ZIP` 为 `Don't summarize`；交付 `v0_Baseline_Inspected.pbix`、`Model_Baseline_Freeze.md`、`Baseline_Summary_Exports/` | `D1`–`D3` 均有桌面端截图与数值依据；导出摘要总行数 `49,008`、卡主 `464` 且未删任何原始行 | `Member 2`、`Member 8` | `Member 2`、组长 |
| `Member 2`（角色 2） | **`macOS`** | `Member 1` 的 `Model_Baseline_Freeze.md` 与 `Baseline_Summary_Exports/`、指南 PDF、02、M5/M6 截图与导出表 | **全程无需打开 `.pbix`**；用 Excel/Python 交付 `KPI_Calculation_Spec.md`、`Reconciliation_Workbook.xlsx`（复算 P1–P5 与 FY17-18 `$50,000` `OVERSPENT`）、`P6_P7_Narratives_Draft.md`（各 `<=600 words`） | P1–P5 独立算出且精确核对指南示例与超标清单；每条 P6/P7 洞察绑定真实图表数字且词数 `<=600` | `Member 5`、`Member 8` | `Member 1`、组长 |
| `Member 3`（角色 3） | `Windows` | `v0_Baseline_Inspected.pbix`、`KPI_Calculation_Spec.md`、02 §2/§7（`M01`–`M04`） | 在独立副本 `v1_P1_P3.pbix` 完成 `Problem 1`（4 Cards）、`Problem 2`（按总额降序 Table）、`Problem 3`（按笔数降序 Table） | P1 精确命中 `49008 / 6,876,303.63 / 140.31 / 464`；P2/P3 总额、笔数与排序经 `Member 2` 对账零偏差 | `Member 2`、`Member 8` | `Member 1`、`Member 2` |
| `Member 4`（角色 4） | `Windows` | `v0_Baseline_Inspected.pbix`、`KPI_Calculation_Spec.md`、`Reconciliation_Workbook.xlsx`、02 §7（`M05`–`M07`） | 在独立副本 `v1_P4_P5.pbix` 完成 `Problem 4`（航空退货 `>=3` 员工表 + 下钻明细表）与 `Problem 5`（FY17-18 自建 `OVERSPENT` 度量值表，降序） | P4 命中 `348(20)/362(6)/198(3)` 且点击 `198` 右表精准 Filter 3 笔明细；P5 锁死 `2017-07-01..2018-06-30` 与 `Member 2` 对账一致 | `Member 2`、`Member 8` | `Member 1`、`Member 2` |
| `Member 5`（角色 5） | `Windows` | `v0_Baseline_Inspected.pbix`、`Model_Baseline_Freeze.md`、`P6_P7_Narratives_Draft.md` | 在独立副本 `v1_P6.pbix` 核验 `Problem 6 Analysis` 散点图（`>=100` 笔、`Scatter*` 口径与 P3 一致）、支持下钻/Tooltip，并嵌入 `<=600` 词分析文本框 | 散点图保留 `ScatterNumberTransactions >= 100` 且气泡数值与 P3 一致；文本框无遮挡截断、英文词数 `<=600` | `Member 6`、`Member 2` | `Member 2`、`Member 6` |
| `Member 6`（角色 6） | `Windows` | `v0_Baseline_Inspected.pbix`、`Model_Baseline_Freeze.md`、`P6_P7_Narratives_Draft.md`、02 §7/§9（`E1`–`E4`, `M08`–`M11`） | 在独立副本 `v1_P7.pbix` 构建 `Problem 7 Your own dashboard`（及视需要 `Problem 7 (if needed)`），审计并处置 `COUNTRY IN ('USA')`（`D3`），无地图且嵌入 `<=600` 词发现文本框 | 至少 2 条有价值发现有交互视觉支撑；`COUNTRY` 范围在图题与文本写明；全页零地图；词数 `<=600` | `Member 5`、`Member 2` | `Member 2`、`Member 7` |
| `Member 7`（角色 7） | `Windows` | `v0_Baseline_Inspected.pbix` 及经复核的 `v1_P1_P3.pbix`、`v1_P4_P5.pbix`、`v1_P6.pbix`、`v1_P7.pbix` | 作为**唯一集成者**将度量值与回答七题所用的视觉对象统一合入 `GroupNo_dataanalytics.pbix`，统一 `1280×720` 主题样式、对齐与页面交互 | 七题覆盖完整、按需使用 P7 备用页、无断链公式或临时测试页、视觉统一、总计行与筛选器状态全部复核 | `Member 8`、`Member 1` | `Member 1`、`Member 8` |
| `Member 8`（角色 8） | `Windows` | 候选 `GroupNo_dataanalytics.pbix`、`Reconciliation_Workbook.xlsx`、[评分标准 PDF](<Assignment_3/Grading Rubrics Assignment 3 - MS POWER BI.pdf>) | 在**另一台 Windows 电脑**执行 `U01`–`U12` 独立端到端 QA、词数统计、`COUNTRY='USA'` 与无地图扫描，完成 4×25 评分表签收与 Moodle 上传回验 | `U01`–`U12` 逐条记录实测结果与截图；未测项绝不虚标 `PASS`；Moodle 上传后下载回测可打开 | `Member 1`、`Member 2` | 组长、`Member 7` |

所有人都必须至少交付一个可独立检查的成果；AI 可以协助编写 DAX、搭建 Excel/Python 对账公式与润色英文，但必须由对应角色本人理解原理、在各自环境实际运行/复算并能够口头解释。严禁预先承诺“一小时做完”，也不得以 AI 静态审阅代替真实测试。

### 0.1 跨成员交接与签收

交付方在本人目录写计划，指定接收成员、固定来源提交、输入 SHA-256、要执行的检查、交回文件和验收依据；经本机成员确认后推送本人分支，并将永久链接交接收方。接收方只在本人分支处理副本，写实际方法、结果、差异和未测范围，追加 SQL 日志并回传固定提交。发起方核对回执，记录采纳、补测或待决定并结案。发现依赖时主动派给对应成员，按 [交接模板](workspaces/HANDOFF_TEMPLATE.md) 执行；仅把消息写好不算已送达。

### 0.2 CW2 与 CW3 八人分工结构对比

| 对比维度 | CW2（MS Access：Animal Hospital） | CW3（MS Power BI：NASDAX P-Card） | 分工调整依据 |
|---|---|---|---|
| **OS 环境配比** | CW2 后期仓库记录为 `1 Mac + 7 Windows`；M4 曾在 macOS 独立复算样例，Access 原生测试由 Windows 角色负责 | CW3 **暂拟** `1 macOS + 7 Windows`（`Member 2` 为 macOS，其余角色需用 Windows Power BI Desktop）；实际成员设备与认领仍待 D5 确认 | 起始数据预装在 `.pbix` 的 `DataModel` 中；视觉构建与单文件组装需在可运行 Power BI Desktop 的 Windows 环境完成，macOS 角色负责可独立复算的口径、对账与文稿 |
| **任务分解重心** | 围绕 OLTP 建库流程拆分：REA 概念图（M1）→ 字典冻结（M2）→ 底库与集成（M3）→ 样例手算（M4）→ 11 条 SQL 查询（M5）→ T01–T22 控制测试（M6）→ 第三轮审计（M7）→ 报表、候选库与 UAT（M8）；后期集成曾由 M8 接手，M3 完成提交前收尾 | 围绕 BI 分析流水线拆分：起始 `.pbix` 盘点冻结（M1）→ 口径规范/Excel 对账/P6-P7 洞察撰稿（M2）→ P1–P3（M3）→ P4–P5（M4）→ P6 散点审计（M5）→ P7 自主仪表板（M6）→ 单文件集成（M7）→ `U01`–`U12` 独立 QA（M8） | CW3 指南 p.1 明确“无需提取或清洗数据”，工作重点转向 DAX 口径、筛选上下文与商业洞察 |
| **评分权重驱动** | 50 分在数据库结构本身：`PK & FK (25)` + `Relationships (25)`，因此投入重兵做字段规则、参照完整性与破坏性写入测试（T01–T22） | 50 分在分析与创新：`Data analysis (25)` + `Creative and Critical Thinking (25)`（且 P6/P7 各自限 `600 words`） | 专门设置 `Member 2`（macOS）统筹独立对账与高质量英文洞察，并让 `Member 5` 与 `Member 6` 分别专注 Problem 6 与 Problem 7 的交互深挖，确保拿稳后 50 分高分档 |
| **独立复核治理** | 已采用固定提交、角色回执、跨成员复核和发起方结案 | CW3 沿用相同交接闭环，并按任务安排数值、文本及桌面端复核人；拟议复核分工在上表，真实执行须有回执 | 防止默认 `SUM`、日期及隐藏筛选器造成错误数字，也防止分析文字脱离图表证据 |

## 1. 开工前的共同操作

1. **先读 [00 总览](00_先读我_总览与待核实清单.md) 并锁定 `D1`–`D5`**：特别是 `D1`（二进制 `DataModel` 中的既有 `Scatter*` 公式与数据类型）、`D2`（`AMOUNT` vs `AMOUNT + TAX` 口径）和 `D3`（航空类别拼写及 Page 7 预置 `TRANSACTIONS.COUNTRY IN ('USA')` 筛选器）。`D1`–`D3` 未经 `Member 1` 桌面端实测前，仅先搭页面骨架，不锁死最终数字结论。
2. **严守 `1 macOS + 7 Windows` 工作边界**：`Member 2`（macOS）**不在 macOS 上安装虚拟机强跑或尝试编辑 `.pbix`**，完全基于 `Member 1` 导出的 `Baseline_Summary_Exports/` CSV、Excel 及 `M5`/`M6` 图表截图开展工作；`Member 1, 3–8` 开工前先确认各自 Windows 电脑已安装可正常打开 `Assignment_3/Group Project Assignment 3 - POWER BI FILE.pbix` 的 Microsoft Power BI Desktop。
3. **本人分支、目录与 `.pbix` 单写者纪律**：按 [AGENTS.md](AGENTS.md) 切换 `role/MX`，在本人 `workspaces/R*_*/` 目录复制 Moodle 原件后编辑。**严禁**在 OneDrive/网盘同步目录中多人同时编辑同一 `.pbix`；Git 也无法自动合并二进制 `.pbix`。**绝对不要直接修改 `Assignment_3/` 原文件**。交接前先保存并关闭 Power BI Desktop，发布固定提交与摘要。
4. **集成前必须留存基线备份与版本命名**：各阶段交付文件按 `v0_Baseline_Inspected.pbix`、`v1_P1_P3.pbix`、`v1_P4_P5.pbix`、`v1_P6.pbix`、`v1_P7.pbix` 命名；`Member 7` 集成前必须先保存干净备份，避免覆盖误操作。
5. **ID 列关闭默认求和规则与禁删原数据（`Week_08/week8_powerBI_productsales.pdf` pp.4, 9；指南 p.1）**：Power BI 会把数值列默认设为 `SUM (∑)`。`EMPID`、`TRANSACTION NUMBER (T#)`、`ZIP` 必须在 `Column tools -> Summarization` 设为 **`Don't summarize`**。同时严禁在 Power Query 删掉退货（`AMOUNT < 0`）或任何原始交易行，并**严禁在任何页面创建地图视觉对象**（指南 p.3；Week 8 教程 p.5）。
6. **Power BI Desktop 中英文菜单对照**：`Home=主页`；`Get data=获取数据`；`Transform data=转换数据`；`Report view=报表视图`；`Table view / Data view=表视图 / 数据视图`；`Model view=模型视图`；`New measure=新建度量值`；`New table=新建表`；`Visualizations=可视化`；`Filters on this visual / page=此视觉对象/此页面上的筛选器`；`Column tools -> Summarization -> Don't summarize=列工具 -> 汇总 -> 不汇总`；`Format -> Edit interactions=格式 -> 编辑交互`；`Export data=导出数据`。

## 2. 成员 1（Member 1）：起始 `.pbix` 盘点、`D1`–`D3` 核实与基线冻结

- **运行环境**：`Windows`（Microsoft Power BI Desktop）
- **前置依赖**：无（全组首位开工角色）
- **输入清单**：[起始 `.pbix`](<Assignment_3/Group Project Assignment 3 - POWER BI FILE.pbix>)、[00 总览](00_先读我_总览与待核实清单.md)、[02 技术蓝图](02_最终版PowerBI架构蓝图与技术规范.md)
- **具体操作与交付物**：
  1. 复制原件至本地非同步目录，重命名为 `v0_Baseline_Inspected.pbix`，用 Power BI Desktop 打开（勿直接改动 `Assignment_3/` 原件）。
  2. **核实 `D1`**：在 `Model view` 与 `Table view` 记录 `TRANSACTIONS` 精确总行数、11 个字段的实际 Data Type 与 Format，并在 Fields 窗格逐一点击已有度量值 `ScatterAverageAmount`、`ScatterNumberTransactions`、`Scattersumamount`，复制其真实 DAX 表达式及检查是否还存在未在布局使用的隐藏度量值/计算列。
  3. **核实 `D2`**：在临时测试页新建两张 Card 对比 `SUM(TRANSACTIONS[AMOUNT])` 与 `SUMX(TRANSACTIONS, TRANSACTIONS[AMOUNT] + TRANSACTIONS[TAX])`，确认哪一个精确等于指南 p.4 示例 **`6,876,303.63`**；核实 `COUNTROWS(TRANSACTIONS) = 49008` 与 `DISTINCTCOUNT(TRANSACTIONS[EMPID]) = 464`（核对完即删除该临时测试页，保持原 8 页结构干净）。
  4. **核验 D3。** 从 M1 固定提交读取 `AIRLINES`、`USA` 和 `INT` 的实际取值。P7 备用页的 USA 条件在 Desktop 的 Drill-through 区。基线记录保留，M6 在自己的副本实测直接打开和从不同来源钻取的结果。
  5. **锁定基线汇总属性**：在 `Table view` / `Column tools` 选中 `EMPID`、`TRANSACTION NUMBER (T#)`、`ZIP`，统一将 `Summarization` 设为 **`Don't summarize`**（金额 `AMOUNT`、`TAX` 保持两位小数格式），保存为 `v0_Baseline_Inspected.pbix`。
  6. **导出摘要给 `Member 2`（macOS）**：在临时或专用导出视图通过视觉对象右上角 `... -> Export data` 导出文件夹 `Baseline_Summary_Exports/`（至少含：① 全量总笔数/总金额/总税额/去重员工数；② 按 `CATEGORY` 汇总的笔数、`SUM(AMOUNT)`、`SUM(TAX)`；③ 按 `COUNTRY` 汇总的笔数与金额；④ `CATEGORY = "AIRLINES"` 且 `AMOUNT < 0` 的明细表；⑤ `2017-07-01` 至 `2018-06-30` 按 `EMPID` 汇总金额且降序表；⑥ 全表最小/最大 `DATE` 与空值/异常值扫描），并撰写 `Model_Baseline_Freeze.md`。
- **独立复核人（Independent Cross-Reviewer）**：`Member 2`（核对导出摘要表完整性与 `D2` 试算数字）、`Member 8`（复核 `v0_Baseline_Inspected.pbix` 能干净打开且未删原始数据行）。
- **验收检查**：`D1`–`D3` 均有清晰截图与原文/DAX 摘录；`Baseline_Summary_Exports/` 覆盖 P1–P5 独立复算所需全部维度；`v0` 保留原始 8 个画布页、无地图、ID 列均设为 `Don't summarize`。

AI Prompt：
```text
我是 BUSI2111 Assignment 3 的 Member 1（Windows 环境）。我刚在 Power BI Desktop 打开了起始 .pbix 副本，正在核实 D1–D3 并准备冻结基线 v0_Baseline_Inspected.pbix。
以下是我的实测截图摘要 / 度量值原文 / 列数据类型清单：[在此粘贴实测数据]。
请依据 02 技术蓝图与 05 思考边界：
1. 对比我看到的 Scatter* 公式、SUM(AMOUNT) 与 SUM(AMOUNT+TAX) 试算结果，判断 D1/D2 是否已经明确闭环；
2. 指出 D3（CATEGORY 航空大小写与 COUNTRY 去重值、Page 7 COUNTRY='USA' 筛选器）对 Problem 4 与 Problem 7 的具体影响；
3. 列出我还需要从 Power BI 导出哪些聚合 CSV 给 macOS 上的 Member 2 才能支撑 P1–P5 独立复算。
不要猜测我未提供的数据类型或公式；未验证项目标为待核实。
```

## 3. 成员 2（Member 2，macOS）：KPI 口径规范、独立对账基准与 P6/P7 洞察撰稿

- **运行环境**：**`macOS`**（Excel for Mac / Numbers / Python / 文本编辑器；**全程无需安装或打开 Power BI Desktop**）
- **前置依赖**：第一阶段依赖 `Member 1` 交付 `Model_Baseline_Freeze.md` 与 `Baseline_Summary_Exports/`；第二阶段 P6/P7 文本定稿依赖 `Member 5` 与 `Member 6` 交付刷新图表截图与导出表。
- **输入清单**：`Model_Baseline_Freeze.md`、`Baseline_Summary_Exports/`、[指南 PDF](<Assignment_3/Group Project Assignment 3 - MS POWER BI.pdf>)、[02 技术蓝图](02_最终版PowerBI架构蓝图与技术规范.md)、`Member 5/6` 图表截图与导出摘要。
- **具体操作与交付物**：
  1. **发布口径规范 `KPI_Calculation_Spec.md`**：根据 `Member 1` 对 `D1`–`D3` 的实测证据，正式冻结全组计算口径：确认 `Total Amount Spent` 使用 `AMOUNT` 还是 `AMOUNT + TAX`（并确保 Problem 3 原文 `$AMOUNT` 独立无误）、锁定航空类别准确字符串、锁定 Problem 5 财年闭区间 `2017-07-01` 至 `2018-06-30` 与 `$50,000` 阈值定义，并明确 Page 7 `COUNTRY` 筛选处置方案。
  2. **构建独立对账工作簿 `Reconciliation_Workbook.xlsx`**（或附带可复现 Python 脚本）：基于 `Baseline_Summary_Exports/` 独立重算并建立期望基准表：
     - Problem 1：`49,008`、`6,876,303.63`、`140.31`（`6,876,303.63 / 49,008`）、`464`；
     - Problem 2 & 3：P2 类别支出按 D2 口径加总对 P1。P3 各类税前总额与笔均额对税前导出，类别笔数合计 `49,008`。分别按支出（P2）与笔数（P3）降序；
     - Problem 4：核验航空退货 `>= 3` 笔的员工恰好为 `EMPID 348 (20)`、`362 (6)`、`198 (3)`，且 `198` 的 3 笔合计 `-4,117.21`；
     - Problem 5：在 `2017-07-01..2018-06-30` 汇总表独立算出全部 `FY总额 > 50,000` 的 `EMPID` 名单与 `OVERSPENT = FY总额 - 50,000` 降序参考表；
     - Problem 6：筛出笔数 `>= 100` 的类别列表，核对其笔数与笔均金额。
  3. **撰写与校准英文分析定稿 `P6_P7_Narratives_Draft.md`**：收到 `Member 5`（P6）与 `Member 6`（P7）发来的实测截图与导出明细后，分别为 Problem 6（散点图 **至少 2 条商业洞察**）与 Problem 7（自主仪表板 **至少 2 条有价值发现**，契合 `Grading Rubrics` `Data analysis 25–21` 最高档要求）撰写精炼英文分析；**每条洞察必须直接引用图上可核对的真实数值，结合指南 p.2 P-Card 收益与侦测性控制边界**，并用词数统计工具确认两段各自严格 **`<= 600 words`**，P7 若跨页则合并计词。
  4. **履行跨岗位交叉复核职责**：负责核对 `Member 1` 基线摘要、`Member 3`（P1–P3）、`Member 4`（P4–P5）、`Member 5`（P6）、`Member 6`（P7）及 `Member 8` 终验页面的输出数字，确保无口径漂移或 AI 幻觉结论。
- **独立复核人（Independent Cross-Reviewer）**：`Member 5`（核对 P6 英文分析中的每个数字与散点图完全一致）、`Member 8`（核查 `Reconciliation_Workbook.xlsx` 计算公式与 P6/P7 各自英文词数 `<= 600 words`）。
- **验收检查**：`Reconciliation_Workbook.xlsx` 可由任一组员在 Excel 打开重算；P1–P5 对账差异记录在案；`P6_P7_Narratives_Draft.md` 附带精确词数统计且每处数字均标明来自哪张导出表/截图。

AI Prompt：
```text
我是 BUSI2111 Assignment 3 的 Member 2（macOS 环境，不使用 Power BI Desktop）。
以下是 Member 1 导出的 Baseline_Summary_Exports 摘要数据 / Member 5 & 6 的刷新图表导出表：[在此粘贴真实摘要数据与口径决定]。
请依据 02 技术蓝图、05 思考边界与 Grading Rubrics（Data analysis 25 分最高档要求）帮我完成两件事：
1. 独立复算 Problem 1–5 汇总预期（含 FY17-18 超 $50,000 的 OVERSPENT 排序清单），指出任何四舍五入尾差或筛选口径风险；
2. 基于以上真实图表的观测数字，起草 Problem 6（至少 2 条散点图洞察）或 Problem 7（至少 2 条管理发现）的英文分析草稿，每题全部分析文字合计 <= 600 words，结合 NASDAX P-Card 治理与侦测性控制边界，不得编造图中未出现的数字或夸张的“已捕获舞弊”结论，并附词数统计。
```

## 4. 成员 3（Member 3）：Problems 1–3 核心 KPI 卡片与类别绩效表

- **运行环境**：`Windows`（Microsoft Power BI Desktop）
- **前置依赖**：`Member 1` 冻结 `v0_Baseline_Inspected.pbix`；`Member 2` 发布 `KPI_Calculation_Spec.md` 与 `Reconciliation_Workbook.xlsx`。
- **输入清单**：`v0_Baseline_Inspected.pbix`、`KPI_Calculation_Spec.md`、`Reconciliation_Workbook.xlsx`、[02 技术蓝图](02_最终版PowerBI架构蓝图与技术规范.md) §2/§7（`M01`–`M04`）。
- **具体操作与交付物**：
  1. 复制 `v0_Baseline_Inspected.pbix` 为 `v1_P1_P3.pbix`（在个人本地目录操作）。
  2. 按照 `02` 第七节与 `KPI_Calculation_Spec.md` 新建显式度量值：`M01 Total Transactions`、`M02 Total Amount Spent`（税前 `SUM(TRANSACTIONS[AMOUNT])`，对齐 M1 固定基线）、`M03 Average Amount per Transaction`、`M04 Total Cardholders`。金额统一设为两位小数（`$#,##0.00` 或 `#,##0.00`），整数设为 `#,##0`。
  3. **构建 `Page 0 (Problem 1)`**：添加 4 张 `Card` 视觉对象分别绑定 `M01`–`M04`，调整字号与标题清晰度，确认精确显示 **`49008`**（或 `49,008`）、**`6,876,303.63`**、**`140.31`**、**`464`**（参见指南 p.4 示例）。
  4. **构建 `Page 1 (Problem 2)`**：添加 `Table` 视觉对象，拖入 `TRANSACTIONS[CATEGORY]` 与 `M02`，点击列头按 `M02` **从高到低（降序）**排序，核对 Total 行等于 P1 总支出。
  5. **构建 `Page 2 (Problem 3)`**：添加 `Table` 视觉对象，拖入 `TRANSACTIONS[CATEGORY]`、`M01 Total Transactions`、`TOTAL EXPENSES ($AMOUNT)`（使用 `SUM(AMOUNT)` 口径）及税前笔均额（税前总额除以已核准的交易笔数），按 `M01 Total Transactions` **从高到低（降序）**排序。
  6. 确认 Pages 0–2 均无意外页面/报表筛选器，将 P2/P3 表格 `Export data` 导出 CSV 与清晰截图发给 `Member 2` 对账，交付 `v1_P1_P3.pbix`。
- **独立复核人（Independent Cross-Reviewer）**：`Member 2`（核对导出 CSV 与 `Reconciliation_Workbook.xlsx` 零偏差）、`Member 8`（检查度量值命名、排序方向与两位小数格式）。
- **验收检查**：P1 四项精确命中指南示例；P2 与 P1 同口径对账，P3 与税前金额、笔数及笔均额基准对账；无 ID 求和错误。

AI Prompt：
```text
我是 BUSI2111 Assignment 3 的 Member 3（Windows 环境），正在 v1_P1_P3.pbix 完成 Problems 1–3。
已冻结口径如下（D2 结论、度量值定义 M01–M04）：[在此粘贴 KPI_Calculation_Spec.md 相关段落及我的截图/导出数值]。
请依据 02 技术蓝图与 05 思考边界检查：
1. Problem 1–3 的卡片与表格字段映射、排序方向（P2 按总支出降序，P3 按交易笔数降序）及小数格式化是否符合指南 p.4；
2. 若 P3 表格总额与 P1 总计出现微差，如何排查 D2 税额口径或视觉/页面筛选器残留；
3. 给出 3 个我交接前应能口头回答的自检问题（含数据粒度与筛选上下文）。
```

## 5. 成员 4（Member 4）：Problem 4 航空退货下钻与 Problem 5 FY17-18 `OVERSPENT`

- **运行环境**：`Windows`（Microsoft Power BI Desktop）
- **前置依赖**：`Member 1` 冻结 `v0_Baseline_Inspected.pbix`；`Member 2` 发布 `KPI_Calculation_Spec.md` 与 `Reconciliation_Workbook.xlsx`。
- **输入清单**：`v0_Baseline_Inspected.pbix`、`KPI_Calculation_Spec.md`、`Reconciliation_Workbook.xlsx`、[02 技术蓝图](02_最终版PowerBI架构蓝图与技术规范.md) §6/§7（`M05`–`M07`）。
- **具体操作与交付物**：
  1. 复制 `v0_Baseline_Inspected.pbix` 为 `v1_P4_P5.pbix`。
  2. **构建 `Page 3 (Problem 4)`**：
     - 新建 `M05 Airline Return Transactions`（按 `D3` 实测确认的航空 `CATEGORY` 拼写及 `TRANSACTIONS[AMOUNT] < 0`）。
     - **左表（员工汇总）**：放入 `TRANSACTIONS[EMPID]`（确认 `Don't summarize`）与 `M05`，在 `Filters on this visual` 设置 `Airline Return Transactions is greater than or equal to 3`，按 `M05` 降序排列。核对结果必须恰好为 `348 (20)`、`362 (6)`、`198 (3)`（指南 p.5）。
     - **右表（明细下钻）**：放入 `TRANSACTION NUMBER (T#)`（确认 `Don't summarize`）、`MERCHANT`、`DATE`、`AMOUNT`。**关键防错**：在右表的 `Filters on this visual` 同样加入 `CATEGORY = "AIRLINES"` 与 `AMOUNT < 0`，否则点击左表员工时会把该员工的普通航空消费或非航空交易也带入右表！
     - **检查交互模式**：选中左表 → `Format -> Edit interactions`，确保对右表的图标是 **Filter（漏斗）** 而非 Highlight（高亮柱），避免出现未选中行灰显而非精准下钻。点击 `EMPID = 198` 实测右表仅显示 `9124 (-181.79)`、`33878 (-2,005.21)`、`33879 (-1,930.21)`。
  3. **构建 `Page 4 (Problem 5)`**：
     - 新建 `M06 FY17_18 Total Spent`（显式 `DATESBETWEEN(TRANSACTIONS[DATE], DATE(2017,7,1), DATE(2018,6,30))`）与官方点名自建的 **`M07 OVERSPENT`**（按 `EMPID` 聚合后与 `50000` 比较，遵循 `02` §7.2 `HASONEVALUE` 或 `SUMX` 规范）。
     - 建 `Table` 视觉对象，放入 `EMPID`（`Don't summarize`）、`M06 FY17_18 Total Spent`、`OVERSPENT`，设置视觉筛选 `OVERSPENT > 0`，按 `OVERSPENT` **从高到低（降序）**排序。
     - 检查表格 `Total` 行数值语义（确保不把全机构总支出减 `50,000` 当作总计），导出 P5 表格 CSV 发给 `Member 2` 逐人核对，交付 `v1_P4_P5.pbix`。课堂纪要提到的超额条形图可作补充，保留逐人清单和自建度量值。
- **独立复核人（Independent Cross-Reviewer）**：`Member 2`（逐行核对 P4 明细与 P5 超标员工名单及 `OVERSPENT` 金额）、`Member 8`（复核 `Edit interactions` Filter 模式及 `M06`/`M07` 财年闭区间公式）。
- **验收检查**：P4 左表仅 3 人、点击 `198` 精准展示 3 笔；P5 `OVERSPENT` 为独立显式 DAX 度量值、财年严格限定 `2017-07-01..2018-06-30`、与 `Reconciliation_Workbook.xlsx` 零偏差。

AI Prompt：
```text
我是 BUSI2111 Assignment 3 的 Member 4（Windows 环境），正在 v1_P4_P5.pbix 实现 Problem 4（航空退货下钻）与 Problem 5（FY17-18 超 $50,000 的 OVERSPENT）。
以下是我的 DAX 公式（M05–M07）、视觉筛选器截图与导出结果：[在此粘贴]。
请依据 02 技术蓝图与 05 思考边界检查：
1. Problem 4 左表与右表筛选器是否分别隔离了“航空且 AMOUNT < 0”与“>= 3 笔”，以及 Edit interactions 是否设为 Filter 而非 Highlight；
2. Problem 5 是否严格按员工先聚合 FY17-18（2017-07-01 至 2018-06-30）再减 $50,000，Total 行是否会误把全公司总额减 50,000；
3. 如果我的输出与 Member 2 的 Excel 对账表不一致，给出按优先级排序的排查步骤，不虚构实测结果。
```

## 6. 成员 5（Member 5）：Problem 6 散点图核验、下钻支持与分析集成

- **运行环境**：`Windows`（Microsoft Power BI Desktop）
- **前置依赖**：`Member 1` 冻结 `v0_Baseline_Inspected.pbix`；与 `Member 2`（macOS）协作完成文案定稿。
- **输入清单**：`v0_Baseline_Inspected.pbix`、`Model_Baseline_Freeze.md`、`Reconciliation_Workbook.xlsx`、`P6_P7_Narratives_Draft.md`（来自 `Member 2`）。
- **具体操作与交付物**：
  1. 复制 `v0_Baseline_Inspected.pbix` 为 `v1_P6.pbix`，打开 `Page 5 (Problem 6 Analysis)`。
  2. **核验既有散点图（`scatterChart`）**：确认 X 轴=`ScatterNumberTransactions`、Y 轴=`ScatterAverageAmount`、Values/Details=`CATEGORY`、颜色渐变=`Scattersumamount`（`#fae99f`→`#be4a47`），确认视觉级筛选器 **`ScatterNumberTransactions >= 100`** 完整存在且未被误删。
  3. **交叉校准散点坐标**：导出散点图底层数据（`... -> Export data`），核对其中的交易笔数、平均金额与总额是否与 Problem 3 一致（仅剔除 `< 100` 笔的小类）；若发现起始 `Scatter*` 公式存在特殊过滤（源于 `D1`），立即记录并通知 `Member 2`。
  4. **增强交互可读性（不破坏原图口径）**：可在散点图 `Tooltips` 加入 `Total Amount Spent` / `Total Cardholders` 等辅助字段，或添加辅助下钻说明，方便答辩/评分演示查看极端类别背后明细。Tooltip 属于组内可选设计，保留原图的 X/Y 轴、颜色含义与 `>=100` 筛选。
  5. 将散点图高清截图与导出表发给 `Member 2` 撰写/校准洞察；收到 `Member 2` 终稿后，选中右侧 `textbox`，删除占位提示 `"Type your analysis here:"`，填入定稿英文分析（包含 **至少 2 条有数据支撑的商业洞察**），调整字体/行距确保一屏完整可读、无滚动条截断，且独立检查词数 **`<= 600 words`**。交付 `v1_P6.pbix`。
- **独立复核人（Independent Cross-Reviewer）**：`Member 6`（核对图表可读性、Tooltip 交互及无排版遮挡）、`Member 2`（逐字核对文本框内每项数据与散点图完全匹配且 `<= 600 words`）。
- **验收检查**：`ScatterNumberTransactions >= 100` 筛选器完好；文本框词数 `<= 600 words`；至少两条聚焦高总额/高笔均/高频低额类别的决策洞察（如采购集中度、差旅/大宗品控或返利谈判）。

AI Prompt：
```text
我是 BUSI2111 Assignment 3 的 Member 5（Windows 环境），负责 Problem 6 Analysis（散点图核验与分析嵌入）。
以下是起始散点图的导出 CSV 数值与 Member 2 给出的洞察草稿：[在此粘贴]。
请依据 02 技术蓝图与 05 思考边界检查：
1. 散点图视觉筛选器 ScatterNumberTransactions >= 100 是否保留完整，各气泡坐标与 Problem 3 对应类别是否一致；
2. 英文洞察草稿中的每一个类别名、笔数、笔均金额和总额是否都能在我的导出表直接核对，是否存在脱离数据的泛泛而谈；
3. 检查总词数是否严格 <= 600 words（若超限给出精简版并标明精准词数），且指出可安全增加的 Tooltip 字段。
```

## 7. 成员 6（Member 6）：Problem 7 自主仪表板构建、`COUNTRY` 筛选器审计与发现集成

- **运行环境**：`Windows`（Microsoft Power BI Desktop）
- **前置依赖**：`Member 1` 冻结 `v0_Baseline_Inspected.pbix`（含 `D3` 调查结论）；与 `Member 2`（macOS）协作完成发现文稿定稿。
- **输入清单**：`v0_Baseline_Inspected.pbix`、`Model_Baseline_Freeze.md`、`P6_P7_Narratives_Draft.md`（来自 `Member 2`）、[02 技术蓝图](02_最终版PowerBI架构蓝图与技术规范.md) §7/§9（`E1`–`E4`、`M08`–`M11`）。
- **具体操作与交付物**：
  1. 复制 `v0_Baseline_Inspected.pbix` 为 `v1_P7.pbix`。
  2. **检查 D3 的钻取范围。** 在 `Problem 7 (if needed)` 的 Drill-through 区核对 `COUNTRY` 与保留所有筛选器设置，分别直接打开和从不同国家钻入。记录图表笔数及分母，对照 M1 的 USA 47,791、INT 1,217。
     - 若分析全公司或对比美国与国际交易，**移除仅保留 `USA` 的页面筛选器**，对照 `COUNTRY` 导出验证两类均纳入；
     - 若仅分析美国交易，在确认实际编码后保留对应筛选，并在标题和分析文字标注范围。每张图记录筛选前后笔数。备用页按需使用，清理空白占位。
  3. **选择有证据支持的业务问题**（紧扣 `Grading Rubrics` `Data analysis 25` 需 **至少 2 条有价值发现** 与 `Creative and Critical Thinking 25` 需易下钻/美观/创新）：
     - 从 `02` 第九节 `E1`（P-Card 合规与拆单/高退货/税负异常侦测）、`E2`（FY17-18 至 FY18-19 月度走势与 6 月底财年结账异动）、`E3`（`US` vs `INT` 及州/商户集中度对比——**严禁使用地图**，改用柱状图/条形图/Treemap/Matrix）、`E4`（Top-N 供应商帕累托集中度与返利/议价机会）中选择合适主题，在 `Page 6 (Problem 7 Your own dashboard)`（及视需要 `Page 7`）搭建图表，按需启用 `M08`–`M11` 度量值。
     - 添加实用交互控件（如 `CATEGORY`、`COUNTRY`、月份切片器 Slicer，或右键 Drill-through / Tooltip 详情），并验证任意切片点击后视觉联动正确；**若为趋势图新增可选 `DimDate_FY`，必须通知 `Member 7/8` 并复测确认不破坏 P1–P6 任何数值**。
  4. **绝对合规红线**：全页**零地图控件**（遵守指南 p.3 `You do not need to create any maps` 与 `Week_08/week8_powerBI_productsales.pdf` p.5 地图受限提示）。
  5. 将清晰截图与关键导出数据发给 `Member 2` 撰写/校验发现文本；把定稿写入右侧 `textbox`（替换 `"Explain your discover from this dashboard here:"`），确认排版美观无遮挡、每个数字与图一致且词数 **`<= 600 words`**。交付 `v1_P7.pbix`。
- **独立复核人（Independent Cross-Reviewer）**：`Member 5`（检查切片器交互、下钻易用性、无地图合规性及排版美观度）、`Member 2`（核对发现文本与导出数值完全一致且词数 `<= 600 words`）。
- **验收检查**：Page 7 `COUNTRY` 筛选器已明确处理并留有记录；至少 2 条紧密呼应 NASDAX P-Card 管理风险/降本收益的交互发现；零地图控件；文本框词数 `<= 600 words`。

AI Prompt：
```text
我是 BUSI2111 Assignment 3 的 Member 6（Windows 环境），负责 Problem 7 自主仪表板（v1_P7.pbix）。
D3 核实结果（COUNTRY 取值及 Page 7 预置 COUNTRY='USA' 处理决定）如下：[在此粘贴]。我计划落地 E1–E4 中的以下主题与图表：[在此描述或粘贴导出摘要]。
请依据 02 技术蓝图、05 思考边界与 Grading Rubrics（Data analysis & Creative and Critical Thinking 各 25 分）提供指导：
1. 这些图表组合（切片器、柱状图/折线图/Matrix/Tooltip）是否能支撑至少 2 条切实可落地的 NASDAX P-Card 管理发现，且完全避开地图控件与多余花哨堆砌；
2. 指出每个视觉对象必须核对的筛选上下文与排序规则，防止出现隐藏筛选或错误总计；
3. 若我引入可选 DimDate_FY，列出对 P1–P6 的回归检查清单。
```

## 8. 成员 7（Member 7）：单文件集中集成、视觉抛光与正式命名组装

- **运行环境**：`Windows`（Microsoft Power BI Desktop）
- **前置依赖**：`v0_Baseline_Inspected.pbix` 以及均已通过各自独立复核人确认的 `v1_P1_P3.pbix`、`v1_P4_P5.pbix`、`v1_P6.pbix`、`v1_P7.pbix`。
- **输入清单**：上述 5 份 `.pbix` 文件及 `KPI_Calculation_Spec.md`。
- **具体操作与交付物**：
  1. **严守单写者集成纪律**：集成期间由 `Member 7` 独占主集成权，先复制 `v0_Baseline_Inspected.pbix`（或以页面/度量值结构最复杂的已验证版本 `v1_P7.pbix` 为底座备份）作为集成候选稿，**严禁多人同时修改同一份 `.pbix`**。
  2. **统一合入度量值与 Pages 0–7 视觉对象**：在候选稿中建立/核对全部标准度量值（`M01`–`M11`，若新建 `_Measures` 空表需隐藏占位列并确保无重名后缀如 `OVERSPENT 2`）；在 Power BI Desktop 中打开源副本与候选稿两个窗口，逐页将经过复核的视觉对象 `Ctrl+C / Ctrl+V` 复制到对应目标页面（`Problem 1`..`Problem 7`），**每贴完一页立即逐项核对**：
     - 视觉对象绑定的度量值名称无断链报错（无红色感叹号/X）；
     - 视觉级与页面级筛选器随复制正确保留（如 P4 右表航空+负值、P5 `OVERSPENT > 0`、P6 `ScatterNumberTransactions >= 100`、P7 `COUNTRY` 筛选处置）；
     - `Page 3 (Problem 4)` 的 `Edit interactions` 仍为 **Filter** 模式；
     - 若有不用 Page 7（`Problem 7 (if needed)`）的情况，按组内决议保留清晰说明或移除空占位页，避免留下未填充的 `"Explain your discover..."` 模板字样。
  3. **统一视觉抛光（对齐 `Creative and Critical Thinking 25`）**：检查全部页面维持 `1280×720` 画布、统一主题色彩（沿用起始 `CY18SU07` 或清爽一致的商务色板）、清晰页眉标题与单位标识（`$` / `%` / 笔数）、文本与数字对齐无截断、无任何多余测试页或未清理的临时度量值。
  4. 保存并另存为官方指定命名格式：**`GroupNo_dataanalytics.pbix`**（用真实组号替换 `GroupNo`，如 `Group5_dataanalytics.pbix`，遵守指南 p.1 与 `Lab/Session 3` Slide 16）。移交 `Member 8` 执行最终 QA。
- **独立复核人（Independent Cross-Reviewer）**：`Member 8`（执行 `U01`–`U12` 全量验收）、`Member 1`（抽检集成后 `TRANSACTIONS` 行数、`EMPID`/`T#`/`ZIP` `Don't summarize` 属性与起始 `Scatter*` 公式未被破坏）。
- **验收检查**：单文件包含全部 7 题完整交付；无断链视觉、无空白占位文本框、无临时测试页、无重名 `_2` 度量值、无地图控件；命名精确匹配 Moodle 要求。

AI Prompt：
```text
我是 BUSI2111 Assignment 3 的 Member 7（Windows 环境），负责把 M3–M6 的四个分支 .pbix 集成进唯一的 GroupNo_dataanalytics.pbix。
以下是我在集成或复制视觉对象时遇到的报错 / 字段断链 / 筛选器差异：[在此粘贴具体页面、度量值名与报错]。
请依据 02 技术蓝图与 05 思考边界给出修复步骤：
1. 如何无损迁移度量值与页面筛选器（如 P4 右表航空退货过滤、Edit interactions=Filter、P6 Scatter>=100、P7 COUNTRY 处置）；
2. 如何排查“视觉对象报错找不到字段/度量值”或“复制后排序/小数位丢失”；
3. 给出集成完成交给 Member 8 前的自检清单，不得假设未复测页面自动通过。
```

## 9. 成员 8（Member 8）：独立端到端 QA（`U01`–`U12`）、跨机打开验证与 `4×25` 评分签收

- **运行环境**：`Windows`（**必须使用不同于 `Member 7` 集成机的另一台 Windows 电脑**）
- **前置依赖**：`Member 7` 交付候选 `GroupNo_dataanalytics.pbix`；`Member 2` 提供 `Reconciliation_Workbook.xlsx` 与 `P6_P7_Narratives_Draft.md` 词数基准。
- **输入清单**：候选 `GroupNo_dataanalytics.pbix`、`Reconciliation_Workbook.xlsx`、`Model_Baseline_Freeze.md`、[评分标准 PDF](<Assignment_3/Grading Rubrics Assignment 3 - MS POWER BI.pdf>)。

### 9.1 独立 QA 测试台账（`U01`–`U12`）

在另一台 Windows 电脑的本地文件夹打开候选 `GroupNo_dataanalytics.pbix`（不在原文件直接乱改，发现缺陷立即按第 10 节模板退回 `Member 7` 或对应责任人修复）。每条必须记录实测结果与截图证据，**未执行项目只能写 `NOT RUN`，严禁预填 `PASS`**：

| 用例 ID | 检查维度 | 操作与核查步骤 | 通过标准（PASS 条件） |
|---|---|---|---|
| `U01` | 基线与模型完整性 | 打开 `Model view` / `Table view` 核对 `TRANSACTIONS` 行数、11 列、`Applied steps` 与列汇总属性 | 总行数 `49,008`、卡主 `464`、未在 Power Query 删掉退货行；`EMPID`、`T#`、`ZIP` 均为 `Don't summarize` |
| `U02` | `D1`–`D5` 闭环核查 | 对照 [00 总览](00_先读我_总览与待核实清单.md) 逐条查验 `D1`–`D5` 核实结论与文档一致 | `D1`–`D3` 有桌面端实测记录；`D4`（真实 `GroupNo` 与 Moodle 提交要求）与 `D5` 已确认 |
| `U03` | Problem 1 基准命中 | 查看 `Page 0 (Problem 1)` 4 张 Card 数值与格式 | 精确显示 `49008`、`6,876,303.63`、`140.31`、`464`（口径与 `D2` 锁定一致） |
| `U04` | Problem 2 & 3 对账与排序 | 导出 P2、P3 表格数据，与 `Reconciliation_Workbook.xlsx` 逐行比对 | P2 按 D2 口径核对总支出并按金额降序。P3 逐类核对税前总额、笔均额和笔数，按笔数降序且全量合计 `49,008` 笔 |
| `U05` | Problem 4 航空退货下钻 | 检查左表人数与笔数；依次点击 `348`、`362`、`198` 观察右表联动 | 左表仅 `348 (20)`、`362 (6)`、`198 (3)`；点击 `198` 时右表精准 Filter 出 `9124 / 33878 / 33879` 3 笔（非灰显 Highlight） |
| `U06` | Problem 5 财年与 `OVERSPENT` | 审查 `M06`/`M07` DAX 公式、`Page 4` 视觉筛选、排序及 Total 行 | 严格限定 `2017-07-01..2018-06-30` 与 `$50,000` 阈值；超标员工与金额同 `Member 2` 零偏差；按 `OVERSPENT` 降序 |
| `U07` | Problem 6 散点图与筛选 | 检查 `Page 5 (Problem 6 Analysis)` 散点图属性、筛选器与文本框 | 保留 `ScatterNumberTransactions >= 100`；点位数值与 P3 对应类别吻合；分析含 `>=2` 条洞察且无遮挡 |
| `U08` | Problem 7 `COUNTRY` 筛选与交互 | 在 P7 实际使用的页面检查页面与钻取区筛选。分别从页签进入、从来源页钻入，核对国家范围及笔数 | `COUNTRY IN ('USA')` 陷阱已明确清除或标明范围；所有切片器、交叉筛选与 Tooltip 响应正常无报错或空白 |
| `U09` | 禁用地图全局扫描 | 逐页检查报表中所有页面的全部视觉对象类型 | 零 `Map` / `Filled Map` / `Azure Map` 控件（100% 符合指南 p.3 与 Week 8 教程 p.5） |
| `U10` | 文本词数与数字真实性 | 分别汇集 P6、P7 各自所有页面的解释文字，用 Word 或脚本按题计词并核对图表数字 | 两段各自严格 **`<= 600 words`**；文中每项金额/百分比/笔数均可在当前刷新图表直接找到，无“占位废话”残留 |
| `U11` | **跨机 Windows 打开复测** | 在**另一台 Windows 电脑**本地非同步盘打开最终 `GroupNo_dataanalytics.pbix`，切换全部页面与切片器 | 无断链、无缺失字体/控件警示、无需额外本地文件链接、所有页面加载完整 |
| `U12` | `4×25` 评分表与 Moodle 回执 | 对照评分标准 4 个维度（各 25 分）逐条签收；上传前核对文件名和截止时间（`2026-12-11 15:00`）。提交人上传后由 M8 留存回执并下载回开，补全本项 | 命名精确为 `GroupNo_dataanalytics.pbix`；依课程政策如实处理 AI 声明（若 `D4` 要求）；从 Moodle 下载回本地可正常打开并保留上传回执 |

### 9.2 `4×25` 评分标准终审签收要点（`Grading Rubrics Assignment 3 - MS POWER BI.pdf` p.1；`Lab/Session 3` Slide 17）

- **Completeness (25)**：Problems 1–7 全部覆盖且表/卡/散点/自主仪表板齐全，无遗留空白模板页。
- **Functionality and Reliability (25)**：全部 7 题计算准确、排序正确、下钻（P4 Filter）与切片器（P7）交互可靠且跨机打开无报错。
- **Data analysis (25)**：最高档（`25–21`）硬指标——**Problem 6 散点图至少 2 条有价值洞察 + Problem 7 自主仪表板至少 2 条有价值发现**，且均有可复算数据支撑、各自 `<= 600 words`。
- **Creative and Critical Thinking (25)**：视觉美观清晰、下钻/上卷流畅、洞察紧扣 NASDAX P-Card 治理风险与降本价值（如区分侦测控制与事前拦截），体现超越基础 6 题的独立思考。

- **独立复核人（Independent Cross-Reviewer）**：`Member 1`（核对最终文件底层 `TRANSACTIONS` 行数与 `Don't summarize` 未被改动）、`Member 2`（复核终版截图数字、`U10` 词数与 `Reconciliation_Workbook.xlsx` 完全一致）。

AI Prompt：
```text
我是 BUSI2111 Assignment 3 的 Member 8（Windows 跨机独立 QA 角色）。
以下是我在另一台 Windows 电脑对 GroupNo_dataanalytics.pbix 执行 U01–U12 的实际测试记录、导出数值对比、P6/P7 文本原文与词数统计：[在此粘贴真实日志与文本]。
请依据 02 技术蓝图、05 思考边界与 Grading Rubrics（4×25 分）审查：
1. U01–U12 中是否存在未测冒充 PASS、未核对跨机环境、ID 默认求和、Page 7 COUNTRY='USA' 遗漏或超 600 词隐患；
2. 逐条对照 Completeness / Functionality and Reliability / Data analysis / Creative and Critical Thinking 四个维度，列出仍未闭环的缺陷与修复责任人；
3. 若一切仅基于我提供的证据，不得替我宣称“all tests passed”或“保证拿满分”，明确写出尚存风险与未测范围。
```

## 10. 遇到问题的交接格式

遇到公式报错、交互失灵、数字与 `Reconciliation_Workbook.xlsx` 不符或跨机打开异常时，复制下面 9 项模板发给对应责任人或复核人，不要只发“跑不出来”或“数字不对”：

```text
文件名 / 版本：
Power BI Desktop 版本 / Windows 环境：
页面名 / 视觉对象或度量值名称与操作步骤：
涉及筛选器（视觉级 / 页面级 / 报表级 / 切片器）：
期望结果：
实际结果与完整报错信息：
是否可在干净 v0 基线副本复现：
最近改动：
截图 / 导出 CSV / 日志位置：
```
