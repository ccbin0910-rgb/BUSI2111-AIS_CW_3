# R6｜全工作文件功能审计与 4×25 评分细则评估报告

- **审计基准**：
  - `Assignment_3/Group Project Assignment 3 - MS POWER BI.pdf`（pp.1–6）
  - `Assignment_3/Grading Rubrics Assignment 3 - MS POWER BI.pdf`（p.1，`4×25 = 100`）
  - `Lab/Session 3 - Lab slides [BUSI2111].pdf`（Slides 5–17）
  - `00`–`05` 仓库规范文档、`origin/role/M1` 冻结源表（49,008 行）、`origin/role/M2` `KPI_Calculation_Spec.md`、`origin/role/M6` 增强候选（`2bb50cc7...`）及 `origin/role/M8` 既往 UAT 报告（`ac8a36f5`）
- **审计范围**：全面核查当前最新提交候选 **`GroupNo_dataanalytics_Enhanced_Candidate.pbix`**（SHA-256 `2bb50cc7...`）以及我们本轮修复/增强后的 **`GroupNo_dataanalytics_Combined_R2_R5_Candidate.pbix`**（SHA-256 `71bd22f5...`）与全仓库治理状态。

---

## 一、功能完整性与可靠性逐项审计台账（Problem 1–7 + U01–U12 + 工程治理）

| 审计项 | 官方 / 仓库要求 | 实证核查结果（49,008 行独立重算 + PBIR 结构 + 实机截图） | 结论 | 尚存缺口 / 风险 |
|---|---|---|---|---|
| **基线数据完整（U01）** | 保留 `TRANSACTIONS` 49,008 行、11 列、不删退货行；`EMPID`、`T#`、`ZIP` 设 `Don't summarize` | 49,008 行、49,008 唯一 `T#`、464 卡主、220 类别、`$6,876,303.63` 税前净额；`v3_model_reference.json` 确认 `EMPID`/`T#`/`ZIP` 均为 `string` + `summarizeBy=none` | **`PASS`** | 无（`D1`–`D3` 均已由 M1/M2 闭环） |
| **Problem 1（U03）** | 4 张 Card 精准命中 `49008`、`6,876,303.63`、`140.31`、`464` | 实机截图 `01_Overview.png` 精确显示 `49008`、`6,876,303.63`、`464`、`140.31`，另配 21 个月趋势图与国家占比图 | **`PASS`** | 小瑕疵：新版 `cardVisual` 与后页旧版 `card` 风格略异；底部环形图与 P7 D1 重复 |
| **Problem 2（U04）** | 按 `CATEGORY` 汇总总支出 Table，从高到低排序 | 全部 220 类精确匹配 M2/独立复算，Top 1 `HOTELS/MOTELS/INNS/RESORT $651,478.39`，Total `$6,876,303.63`，降序准确，配右侧条形图 | **`PASS`** | 右侧 220 类条形图需滚动且长名截断（建议聚焦 Top 15–20） |
| **Problem 3（U04）** | 按 `CATEGORY` 展示笔数、`$AMOUNT`、笔均，按笔数降序 | 全部 220 类零偏差，Top 1 `EATING PLACES, RESTAURANTS (5268 / 430,473.22 / 81.71)`，Total `49008 / 6,876,303.63 / 140.31`，降序准确 | **`PASS`** | `ScatterNumberTransactions` 未设千分位逗号（显示 `5268` 而非 `5,268`） |
| **Problem 4（U05）** | 航空退货 `>=3` 笔员工表（`348=20, 362=6, 198=3`）+ 明细下钻表（Filter 模式） | 左表精确命中 `348 (20) / 362 (6) / 198 (3)`；`page.json` 确认 `DataFilter` 单向下钻；右表含 `T#`/`MERCHANT`/`Refund Amount`/`DATE` | **`PASS`** | 两张表底部均留有空白孤立的 `Total` 字符行（建议关闭 `total` 行） |
| **Problem 5（U06）** | FY17/18（`2017-07-01..2018-06-30`）超 `$50,000` 员工表，自建 `OVERSPENT` 度量，降序 | 精确命中全部 `10` 人（`190, 327, 46, 77, 308, 66, 12, 270, 158, 141`），总支出 `$757,000.38`，总超额 `$257,000.38`，`OVERSPENT` 锁定过滤 `isLockedInViewMode=true` 降序，与 P8 模拟器完全隔离 | **`PASS`** | 表底 `OVERSPENT` Total 留白（防错设计合理，可在标题/注脚说明）；条形图标签四舍五入至整美元而表格保留两位小数 |
| **Problem 6（U07, U10）** | 保留 `>=100` 笔散点图 + `>=2` 条洞察（`<=600 words`） | 保留 `ScatterNumberTransactions >= 100L`（70 类）与黄→红渐变；右侧 245 词给出 2 条高质量数据支撑洞察（Restaurants vs Hotels、Misc. Publishing 高均额小总额） | **`PASS`** | 视觉风格未与前后页统一（缺页眉栏与 `Open review queue →` 按钮——`Combined` 版已补齐按钮） |
| **Problem 7（U08, U10）** | `>=1` 个自主仪表板 + `>=2` 条有价值发现（`<=600 words`）；处置 `COUNTRY='USA'` 陷阱 | Page 6/7 均已清除 `COUNTRY='USA'` 残留筛选器（`pageFilters=0`）；双页+两辅助页合计 **582 词 `<= 600`**；提出 4+ 条严密量化发现（Top 5 供应商 `10.39%`、INT 4 月 `83.36%` vs 余月 `1.30%` 持续性检验、IL 笔数 vs 金额双抽样、4→6 月 `-$146.7k` 双分母与航空贷记敏感性测试） | **`PASS`（有可优化点）** | D1 视觉过密（19 控件导致 Top 5 柱图只露 4 条、`US cities` 截断、固定 INT 卡未标 “INT only”）；D2 `Charges and credits` 贷记条 2px 过细、瀑布图缺千分位逗号 |
| **禁地图扫描（U09）** | 全文件 0 地图控件（指南 p.3；Week 8 p.5） | 全 10 页（及扩展后 12 页）`0` 地图控件 | **`PASS`** | 无 |
| **导航与交互按钮（R2）** | 所有页面跳转与钻取按钮清晰可用 | **原 Enhanced Candidate 存在显著 UX 缺陷**：全 12 个按钮无 `Ctrl+click` 提示、无 hover/disabled 态、`visualHeader` 遮挡矮按钮、Page 5 缺按钮、Page 8 缺 `← Back` | **`PARTIAL`（原版）→ `PASS (Static)`（修复版）** | **须在 Power BI Desktop 实机按住 `Ctrl+Click` 复测修复版** |
| **M2 五项企业级功能（R4）** | 异常审查中心、疑似重复、退款核对、可调门槛模拟、交接导出 | 5 项离线版全部落地且数字经 49,008 行独立重算零偏差；但存在 4 个深度盲区（118 笔当日退款漏配含 EMP 348 全部 20 笔 SAS、131 组 `$629.8k` 拆单绕过单笔门槛、`$2,500` 排序把大额压在 4,761 行后、单行离线导出） | **`Implemented (4) + Partial (1)`** | 新增 Page 10–11 已补齐拆单/税务/FY19预警；同日退款匹配 DAX 已附于 `R5_Optional_Advanced_DAX_Measures.dax` |
| **静态校验脚本兼容性** | `scripts/verify_cw3_repo.py` 自动扫描 `.pbix` | **重要审计发现**：本地 `main`（`01b87cf`）上的 `scripts/verify_cw3_repo.py` 仅支持旧版 `Report/Layout`，扫描 PBIR 格式的 `Enhanced_Candidate.pbix` 会误报 `FAIL`！`origin/role/M6` 已修复该脚本支持 PBIR，但尚未合入 `main` | **`GAP（脚本版本滞后）`** | 建议合并 M6 的 `scripts/verify_cw3_repo.py` 更新至 `main` |
| **跨角色闭环与提交门槛（U11–U12, D4–D5）** | M2 复核、M7 单文件接收、M8 另一台 Windows 终验、真实 `GroupNo` 命名、Moodle 上传回开 | M8 仅对 12-05 旧 8 页版完成 UAT；针对 12-07 10 页增强版（及本轮 12 页版），**M2 回执、M7 接收、M8 跨机实测、D4 正式 `GroupNo` 命名、D5 真名认领与 U12 Moodle 上传回验均为 `NOT_RUN`** | **`BLOCKER / NOT_RUN`** | **截止时间 `2026-12-11 15:00` 前必须完成人工闭环！** |

---

## 二、对照官方评分细则（`Grading Rubrics Assignment 3 - MS POWER BI.pdf`）分项打分预估

评分标准共 4 个维度，各占 **25 分**（总分 **100 分**；占课程总评 **10%**）。以下严格按最高档（`25–21`）原文要求，给出**保守估计**与**乐观估计**，对比“现状直接提交（M6 10 页增强版）”与“采纳本轮 R2+R5 修复增强版并完成人工终验后”：

### 1. Completeness（完整性，满分 25）
- **最高档（25–21）原文**：*"In-depth coverage of all seven questions in the assignment with tables, visualizations and analyses"*
- **现状评估（M6 10 页增强版）**：**`23–24 / 25`**
  - **得分依据**：全部 7 题覆盖极深——P1–P5 均配备了表+图联动与清晰标题，P6 完整保留散点图与 245 词洞察，P7 拥有 2 张决策级自主仪表板 + 2 张企业级审查工作流页，0 占位符。
  - **轻微扣分风险**：文件名仍是占位符 `GroupNo_dataanalytics_Enhanced_Candidate.pbix`（提交前未改成真实组号会直接影响完整性印象）；`TAX` 字段完全未涉及。
- **采纳 R2+R5 并完成 D4 正式命名后**：**`24–25 / 25`**（全部 11 个原始列包括 `TAX` 均被深度利用，命名合规，无死角）。

### 2. Functionality and Reliability（功能性与可靠性，满分 25）
- **最高档（25–21）原文**：*"All seven questions in the assignment have been accurately answered, analyzed and visually presented"*
- **现状评估（M6 10 页增强版）**：**`21–23 / 25`（若阅卷老师单击按钮无反应误判失效，存在掉至 `19–21` 的风险！）**
  - **得分依据**：7 题核心数值与排序 100% 准确（经 M1/M2 及本轮 49,008 行独立重算零偏差），P4 Filter 联动、P5 锁定 `OVERSPENT`、P6 `>=100` 筛选、0 地图、P7 无残留 `'USA'` 筛选均准确可靠。
  - **主要失分点（高风险）**：① 全部 12 个导航按钮在 Desktop 中无 `Ctrl+click` 提示、无悬停反馈且有 `visualHeader` 遮挡，阅卷老师在 Desktop 直接点击无反应会严重损害“可靠性”观感；② 尚未经过 M8 第二台 Windows 电脑跨机实测验证（U11 未闭环）。
- **采纳 R2 按钮修复 + 完成 M8 跨机实测后**：**`23–25 / 25`**（消除按钮误判风险 + 补齐 `← Back` 返回闭环 + 跨机验证确认零报错）。

### 3. Data analysis（数据分析，满分 25）
- **最高档（25–21）原文**：*"Successfully discusses two insights from the scatter chart and two valuable discoveries from the additional dashboards"*
- **现状评估（M6 10 页增强版）**：**`23–24 / 25`**
  - **得分依据**：稳居最高档！P6（245 词）给出 2 条极具管理操作性的量化洞察（频率 vs 总额、高均额小总额）；P7 两页（377 词）给出超越常规的 4 条严密量化发现（Top 5 集中度 + 单月 `83.36%` vs 余月 `1.30%` 持续性反证 + IL 双口径抽样 + 4→6 月双分母分解与剔除航空贷记敏感性测试），加上 P8/P9 审查规则总计 582 词稳守 `<=600` 红线，且措辞克制严谨（绝不胡乱断言舞弊）。
  - **进一步拔高空间**：未挖掘 `TAX` 异常（`$30.3k`、`292%` 税率污染）、未发现 Amazon 实际分散在 `506` 个账单名反超 United 成真 #1、未揭示 `EMP 308` 单日 51 笔 `$73.9k` 解释 4 月峰值、未对 FY18/19 在途财年发出超支预警。
- **采纳 R5 两张新增创新页后**：**`24–25 / 25`**（几乎触顶：既有严密反证思维，又以 49,008 行真实数据贯通税务/主数据/拆单/财年截止/事中预警五大 AIS 支柱）。

### 4. Creative and Critical Thinking（创意与批判性思维，满分 25）
- **最高档（25–21）原文**：*"Attractive visualizations, easy to drill down or up, impressive power BI dashboards design, excellent data interpretation skills, innovative features beyond requirements"*
- **现状评估（M6 10 页增强版）**：**`20–22 / 25`**
  - **得分亮点**：已落地 M2 五项企业级功能（`Review queue` + 隐藏钻取页 `Case evidence` + 可调 `$500–$10k` What-if 滑块 + 可导出交接单），远超一般学生提交的 7 张静态表。
  - **明确扣分/减分点**：
    1. **易操作性受阻（`easy to drill down or up` 受损）**：按钮无 `Ctrl+click` 指引与悬停/禁用态、缺 `← Back` 返回按钮；
    2. **对照 GitHub 教程的美学硬伤**：P7 D1 塞 19 个控件过密（Top 5 只露 4 条、`US cities` 截断）、P7 D2 `Charges and credits` 贷记条仅 2 像素、沿用 2 张教材明确反对的 96%/4% 环形图、未用自定义 JSON Theme、千分位与日期格式跨页不统一、P5 视觉割裂；
    3. **批判性广度留白**：完全未用 `TAX` 列、未挑战原始账单名（Amazon 506 变体）、未从“事后侦测”迈向“事中预警（FY18/19 5M Pace）”和“会计截止性检验（2018-06-30 周六跨期）”。
- **采纳 R2 按钮修复 + R5 两张创新页 + R3 主题/高优视觉抛光后**：**`23–25 / 25`**（完整兑现“美观 + 易上下钻取 + 卓越解读 + 超越题面要求的前瞻内控创新”全部 5 项最高档关键词！）。

---

## 三、总分预估汇总表（仅供参考，不构成教师实际评分承诺）

| 评分维度（满分 25） | 现状版本（M6 10 页原版，直接提交） | 采纳本轮 R2+R5 增强版 + 完成实机与 D4/D5 终验 | 关键提分杠杆 |
|---|---:|---:|---|
| **Completeness (25)** | 23–24 | **24–25** | 改正式组号命名 + 覆盖 `TAX` 全 11 列 |
| **Functionality & Reliability (25)** | 20–23 *(按钮风险)* | **23–25** | 修复 `Ctrl+click` 按钮 UX + 补 `← Back` + M8 跨机实测 |
| **Data analysis (25)** | 23–24 | **24–25** | 新增税务/506 Amazon/FY19预警/拆单/截止性硬证据 |
| **Creative & Critical Thinking (25)** | 20–22 | **23–25** | 彻底打通“事中预警 + 主数据整合 + 税务真实性 + 顺畅钻取” |
| **合计预估（满分 100）** | **86–93 分**（若按钮被误判损坏约 84–89） | **94–98+ 分（稳居 First-Class / High Distinction 顶尖档）** | **提分幅度约 +6 至 +10 分，且大幅降低阅卷扣分风险** |

---

## 四、最终提交 Moodle 前（截止 `2026-12-11 15:00`）必做放行清单

1. **【必须，2 分钟】Windows Power BI Desktop 实机打开与点击验收**：
   - 打开 `GroupNo_dataanalytics_Combined_R2_R5_Candidate.pbix`（若偏保守只想要零修改基线，则打开 `GroupNo_dataanalytics_R5_BaselineSafe_Innovations.pbix`）；
   - 切至每一页（Pages 0–11），确认 Page 10（`Tax & cutoff audit`）与 Page 11（`FY19 pace & vendor`）全部卡片/柱图/表格正常渲染无红色报错；
   - 按住 **`Ctrl + 左键点击`** 实测 `Open review queue →`、`← Back`、`Spending drivers →`、`← Procurement review`、先选一行交易再 `Ctrl+Click` `Open case evidence →`、以及 Page 10↔11 互通按钮；
   - 可选：在 `View → Themes → Browse for themes` 导入 `NASDAX_Executive_Theme.json` 并把 `Scattersumamount` 格式改为 `#,0.00`、`ScatterNumberTransactions` 改为 `#,0`（注意 P1 若想严格保留 `49008` 不加逗号，保持 `Total Transactions = 0` 即可）。
2. **【必须】确认 `D4` 与 `D5`**：
   - 将最终定稿另存为 **`<真实组号>_dataanalytics.pbix`**（替换 `GroupNo`）；
   - 核实 Moodle 是否要求附带 AI Coversheet（若需要，用 `python -X utf8 handoff_logs/query_logs.py --sql "SELECT * FROM v_ai_coversheet_ledger;"` 导出如实台账）；
   - 记录 M2/M7/M8 签收与真实成员映射。
3. **【必须】M8 跨机实测 + Moodle 上传后下载回开验证（`U11` / `U12`）**：
   - 由另一台 Windows 电脑本地非同步盘打开最终 `<真实组号>_dataanalytics.pbix` 抽检确认零报错；
   - 上传至 Moodle 后，**立即从 Moodle 重新下载刚提交的文件回本地打开一次**，截图留存上传回执。
