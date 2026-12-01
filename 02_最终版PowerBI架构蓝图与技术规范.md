# NASDAX P-Card｜Power BI 架构蓝图与技术规范（工作版）

版本：2026-12-01 R3。保留“最终版”命名以便对齐 CW2 交付文档结构，不代表已通过 Windows Power BI Desktop 实测验收。本规范以 [指南原文](<Assignment_3/Group Project Assignment 3 - MS POWER BI.pdf>)、[评分标准](<Assignment_3/Grading Rubrics Assignment 3 - MS POWER BI.pdf>)、[起始 .pbix](<Assignment_3/Group Project Assignment 3 - POWER BI FILE.pbix>) 与 `Week_08` / `Lab/Session 3` 为依据，是组内推荐实现方案而非唯一官方模板；所有尚未在 Windows Power BI Desktop 打开 `DataModel` 验证的内部属性一律标注为 `待核实`。

## 一、依据、假设与提交门槛

官方指南明确要求基于提供的起始 `.pbix`（`Group Project Assignment 3 - POWER BI FILE.pbix`，指南正文称为 `GroupNo_dataanalytics_template.pbix`）完成 7 个分析问题，并于 `2026-12-11 15:00` 前向 Moodle 提交命名为 `GroupNo_dataanalytics.pbix` 的单个 Power BI 文件（占总成绩 10%，见指南 p.1, p.3–6；`Lab/Session 3` Slide 16）。官方明确规定**无需提取或清洗数据**（p.1；`Lab/Session 3` Slide 8）、**无需或不应创建地图**（p.3；`Week_08/week8_powerBI_productsales.pdf` p.5），且 Problem 6 与 Problem 7 的文字解释**各自不得超过 600 词**（p.5–6）。

对 `Assignment_3/Group Project Assignment 3 - POWER BI FILE.pbix`（1,509,383 字节）的直接 ZIP/UTF-16LE 解析已确认以下事实：
- ZIP 没有独立 `DataMashup` 条目。M1 在模型分区中读取了 Excel 来源、提升表头和类型转换三个 Power Query 步骤。分析使用文件内的缓存。
- `DiagramLayout` 仅包含 1 张表节点：`TRANSACTIONS`。
- `Report/Layout` 已定义 **8 个画布页面（`1280×720`）**：Page 0–4（`Problem 1`–`Problem 5`，当前均为空白）、Page 5（`Problem 6 Analysis`，含既有 `scatterChart` 与文本框）、Page 6（`Problem 7 Your own dashboard`，含占位文本框）、Page 7（`Problem 7 (if needed)`，含占位文本框及一条预置页面筛选器 `TRANSACTIONS.COUNTRY IN ('USA')`）。
- [M1 基线与桌面证据](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/94081a527e810a0236cf5873dcca6a48bc20de00/workspaces/R1_Baseline/Model_Baseline_Freeze.md)读取了压缩模型，提供逐行导出、元数据和桌面查询截图。模型含一个业务表及两张系统日期表。

**本方案设计假设与待核实门槛**：
- **核心模型选择**：保持起始 `.pbix` 的**单表 `TRANSACTIONS` 模型**作为基线，不强行拆分为多张 3NF 表（Power BI 分析模型优先星型或宽表汇总，且官方已明确无需清洗/重构数据源）。如 Problem 7 需要按财年/月度切片，优先在 DAX 或自带日期层次上验证；仅在确实必要时才考虑新增轻量断开/辅助日期表 `DimDate_FY`（`设计假设`，见第二节与第五节）。
- **核心待核实清单（`D1`–`D5`，与 `00` 保持一致）**：
  - `D1`：M1 核实 49,008 行、11 列、交易号唯一和三个 Scatter 度量。仍待列属性截图及 TAX 格式保存、重开确认。
  - `D2`：税前 `SUM(AMOUNT) = 6,876,303.63`，含税为 `6,906,588.47`。使用税前基准，须取得 M2 独立回执。
  - `D3`：航空精确值 `AIRLINES`。源数据含 `USA` 47,791 笔、`INT` 1,217 笔。P7 备用页的 USA 条件在桌面钻取区显示，M6 待实测进入路径。
  - `D4`：正式组号 `GroupNo` 及 Moodle 是否仅提交单个 `.pbix`（指南仅写 `GroupNo_dataanalytics`，仓库 `handoff_logs/schema.sql` 保留了 `v_ai_coversheet_ledger` 以防课程要求 AI 声明表）。
  - `D5`：8 人中 `1 macOS (Member 2) + 7 Windows` 的真实成员认领与跨机截图/表格交接流程确认。

**提交门槛**：必须全部覆盖 Problems 1–7，满足评分标准 `4 × 25 = 100` 分要求（特别是 `Data analysis` 最高档要求的“散点图 2 条洞察 + 自主仪表板 2 条有价值发现”），所有度量值经 `Member 2` 独立对账一致，Problem 6 与 Problem 7 各自 `<= 600` 词，由 `Member 8` 在另一台 Windows 机器上完成 `U01`–`U11` 及 `U12` 的上传前核对。上传后用回执和下载回开结果补齐 `U12`。

## 二、Power BI 数据模型语义与报表页面架构

下方的语义关系图展示起始 `.pbix` 的基线单表模型，以及 Problem 7 如需跨财年/月度时间智能时可选的 `DimDate_FY`（`设计假设`，默认基线不强制添加，以免增加模型维护复杂度）：

```mermaid
erDiagram
    TRANSACTIONS {
        string TRANSACTION_NUMBER_T "唯一交易号 (T#)"
        date DATE "银行入账日期 (2017-03-01..2018-11-30)"
        int EMPID "持卡员工ID (Don't summarize)"
        string CATEGORY "商户类别"
        string MERCHANT "商户名称"
        string CITY "商户城市"
        string STATE "商户州"
        string ZIP "邮编 (Don't summarize)"
        string COUNTRY "US 或 INT (待核实D3)"
        decimal AMOUNT "税前交易金额 (退货为负)"
        decimal TAX "税额"
    }
    DIM_DATE_FY_OPTIONAL {
        date DateKey PK "可选辅助日历主键 (设计假设)"
        string FiscalYear "FY2016-17 / FY2017-18 / FY2018-19 (6/30结)"
        int FiscalMonthOrder "财年月份排序 (Jul=1..Jun=12)"
    }
    DIM_DATE_FY_OPTIONAL ||--o{ TRANSACTIONS : "可选 1:* 单向筛选 (设计假设)"
```

- **数据粒度（Grain）**：`TRANSACTIONS` 中**每一行代表银行入账的一笔 P-Card 刷卡或退货交易**（由 `TRANSACTION NUMBER (T#)` 唯一标识，待 `D1` 在桌面端验证无重复行）。同一名员工（`EMPID`）在同一天、同一商户（`MERCHANT`）可以有多笔交易（指南 p.5 Problem 4 示例 `EMPID 198` 在 `5/14/2018` 就有 `33878` 和 `33879` 两笔 `UNITED AIRLINES` 退货）。

| 模型对象 / 关系 | 基数与筛选方向 | 本方案处理 | 依据或风险 |
|---|---|---|---|
| `TRANSACTIONS`（核心事实/事件表） | 单表基线（起始 `.pbix` 原状） | 保留全部原始行与 11 个列；所有 KPI 通过显式 DAX 度量值聚合 | 起始 `DiagramLayout` 仅此 1 表；指南 p.1 明确不要求清洗/拆表 |
| `TRANSACTIONS` 隐含聚合上下文 | 视觉对象按 `CATEGORY` / `EMPID` / `MERCHANT` 分组 | 对 `EMPID`、`T#`、`ZIP` 关闭默认汇总（`Don't summarize`） | `Week_08/week8_powerBI_productsales.pdf` p.4, 9：数值列默认 `SUM (∑)` |
| `DIM_DATE_FY_OPTIONAL` → `TRANSACTIONS[DATE]`（**`设计假设`可选**） | `1 : *` 单向筛选（日历筛交易） | 基线版 Problem 5 直接在 DAX 使用 `DATESBETWEEN(..., DATE(2017,7,1), DATE(2018,6,30))`；仅当 Problem 7 需要整齐的财年切片器时才引入独立日期表 | 避免 Auto Date/Time 隐藏表膨胀或破坏既有时间轴；若引入日期表需关闭默认日期层次冲突并全量复测 Problem 5 |

### 起始 `.pbix` 8 页报表画布架构（直接观测自 `Report/Layout`）

| Page 索引 | `displayName`（页面标签） | 内部 `name` | 起始 `.pbix` 已有内容 | 目标任务与责任人 |
|---|---|---|---|---|
| `Page 0` | `Problem 1` | `ReportSection318396ad0b4c5ab0601c` | 空白画布（`1280×720`），无页面筛选器 | Problem 1（4 个 KPI Cards）— `Member 3` |
| `Page 1` | `Problem 2` | `ReportSection9f2f9ac016db2cc6dc54` | 空白画布（`1280×720`），无页面筛选器 | Problem 2（类别总支出 Table，降序）— `Member 3` |
| `Page 2` | `Problem 3` | `ReportSection51f316bc965552e94039` | 空白画布（`1280×720`），无页面筛选器 | Problem 3（类别笔数/总额/均额 Table，按笔数降序）— `Member 3` |
| `Page 3` | `Problem 4` | `a8ac3e1d117ee81d99db` | 空白画布（`1280×720`），无页面筛选器 | Problem 4（航空退货 `>=3` 员工表 + 交易下钻明细表）— `Member 4` |
| `Page 4` | `Problem 5` | `afcc67324b54f02c88ad` | 空白画布（`1280×720`），无页面筛选器 | Problem 5（FY17-18 超 `$50,000` 员工表 + `OVERSPENT`）— `Member 4` |
| `Page 5` | `Problem 6 Analysis` | `ReportSection` | 左侧 `scatterChart`（`x=9.24, w=980.27`，含 `ScatterNumberTransactions >= 100` 视觉筛选器与 `#fae99f`→`#be4a47` 渐变）；右侧 `textbox`（`x=989.51, w=290.49`，`"Type your analysis here:"`） | Problem 6（保留散点图 + 补全 `<=600` 词分析及交互验证）— `Member 5` + `Member 2` |
| `Page 6` | `Problem 7 Your own dashboard` | `ReportSectionfc0ac0182030085537c9` | 右侧 `textbox`（`x=989.51, w=290.49`，`"Explain your discover from this dashboard here:"`）；无页面筛选器 | Problem 7 主自主仪表板（图表/切片器 + `<=600` 词发现说明）— `Member 6` + `Member 2` |
| `Page 7` | `Problem 7 (if needed)` | `ReportSectionb4e3653376e3c5a40e23` | 右侧 `textbox`；**预置页面级筛选器 `Filterd4991870bed2369e2052`: `TRANSACTIONS.COUNTRY IN ('USA')`** | Problem 7 扩展仪表板（**须先处理 `D3` 筛选器陷阱**，或按需要启用/重命名）— `Member 6` + `Member 2` |

## 三、官方要求与属性追溯

| 来源位置 | 原文属性 / 要求 | Power BI 模型 / 报表归属 | 归属与计算理由 |
|---|---|---|---|
| 指南 p.3 Table 1 #1 | `CITY`（Merchant's city） | `TRANSACTIONS[CITY]` | 商户城市属性；可用于 Problem 7 非地图类区域分析 |
| 指南 p.3 Table 1 #2 | `CATEGORY`（Merchant's category） | `TRANSACTIONS[CATEGORY]` | Problem 2、3、6 的核心分组维度，及 Problem 4 航空筛选项（`D3` 核实拼写） |
| 指南 p.3 Table 1 #3 | `COUNTRY`（Merchant's country: `US` / `INT`） | `TRANSACTIONS[COUNTRY]` | 区分美国本土与国际交易；Page 7 预置 `'USA'` 筛选器须核实（`D3`） |
| 指南 p.3 Table 1 #4 | `DATE`（Bank posting date） | `TRANSACTIONS[DATE]` | Problem 4 明细展示、Problem 5 财年 `2017-07-01..2018-06-30` 过滤、Problem 7 趋势分析；注意银行入账可能滞后实际消费数天 |
| 指南 p.3 Table 1 #5 | `EMPID`（Unique employee ID） | `TRANSACTIONS[EMPID]`（设 `Don't summarize`） | Problem 1 `DISTINCTCOUNT` 算持卡人数；Problem 4 与 5 的员工分组键 |
| 指南 p.3 Table 1 #6 | `MERCHANT`（Merchant name） | `TRANSACTIONS[MERCHANT]` | Problem 4 右侧下钻表必显列；Problem 7 供应商集中度/议价分析维度 |
| 指南 p.3 Table 1 #7 | `STATE`（Merchant's state） | `TRANSACTIONS[STATE]` | 州级维度；国际交易有特殊代码故禁止做地图（指南 p.3） |
| 指南 p.3 Table 1 #8 | `TRANSACTION NUMBER (T#)`（Unique transaction ID） | `TRANSACTIONS[TRANSACTION NUMBER (T#)]`（设 `Don't summarize`） | Problem 4 明细表必显列；用于核查交易笔数与唯一性（`D1`） |
| 指南 p.3 Table 1 #9 | `TAX`（Taxes amount） | `TRANSACTIONS[TAX]` | 税费金额；须与 `AMOUNT` 共同验证 `D2` 总支出定义，也可在 Problem 7 分析税负异常 |
| 指南 p.3 Table 1 #10 | `ZIP`（Merchant's city zip code） | `TRANSACTIONS[ZIP]`（设 `Don't summarize`） | 邮政编码文本/编号属性，严禁求和 |
| 指南 p.3 Table 1 #11 | `AMOUNT`（Transaction amount before tax） | `TRANSACTIONS[AMOUNT]` | 核心金额字段；正数为消费，负数为退货/退款（Problem 4） |
| 指南 p.4 Problem 1 | 4 项全量 KPI，Cards 展示 | Page 0：`M01`–`M04` 绑定 4 张 Card | 与示例 `49008 / 6,876,303.63 / 140.31 / 464` 对齐（`D2`） |
| 指南 p.4 Problem 2 | 每类别总支出 Table，高→低排序 | Page 1：Table（`CATEGORY`, `M02`）按 `M02` 降序 | 明确要求按总支出降序 |
| 指南 p.4 Problem 3 | 每类别笔数、总 `$AMOUNT`、笔均，按笔数高→低 | Page 2：Table（`CATEGORY`, `M01`, `M02`, `M03`）按 `M01` 降序 | 原文写 `$AMOUNT`；`M02` 已按税前 `SUM(AMOUNT)` 与 M1 基线对齐 |
| 指南 p.5 Problem 4 | 航空退货 `>=3` 次员工表 + 交易明细下钻表 | Page 3：左表（`EMPID`, `M05`）+ 右表（`T#`, `MERCHANT`, `DATE`, `AMOUNT`） | 利用 Power BI 原生交叉筛选实现点击员工联动明细 |
| 指南 p.5 Problem 5；Lab Slide 13 | FY17-18 超 `$50,000` 员工、总支出、自建 `OVERSPENT` 度量值、降序 | Page 4：Table（`EMPID`, `M06`, `M07`）筛选 `M07 > 0` 按 `M07` 降序 | 明确要求新建简单 DAX 度量值 `OVERSPENT` |
| 指南 p.5–6 Problem 6 | 散点图（`>=100` 笔）+ `>=2` 条洞察（`<=600` 词） | Page 5：保留预置 `scatterChart` + 右侧 `textbox` | 最高分档 Rubric 要求两条可落地的决策洞察 |
| 指南 p.6 Problem 7；Rubric p.1 | `>=1` 个自主仪表板 + 解释发现（`<=600` 词） | Page 6（及视需要 Page 7）：交互视觉对象 + 右侧 `textbox` | `Data analysis` 最高档需 2 条有价值发现；`Creative & Critical Thinking` 考察易下钻/美观/创新 |

## 四、字段字典、数据类型与 Power Query / 格式化规则

**全局格式化与汇总约定**：
1. 依据 `Week_08/week8_powerBI_productsales.pdf`（pp.4, 9），Power BI 会把所有数字类型字段默认设置为 `SUM (∑)`。因此凡属于**识别码或地理编码**的列（`EMPID`、`TRANSACTION NUMBER (T#)`、`ZIP`），必须在 `Column tools -> Summarization` 中统一设为 **`Don't summarize`**。
2. 金额类字段及度量值（`AMOUNT`、`TAX`、`Total Amount Spent`、`Average Amount`、`OVERSPENT`）统一显示为两位小数（`$#,##0.00` 或 `#,##0.00`，对齐指南 p.4–5 示例样式 `6,876,303.63`、`-2,005.21`）；交易笔数与人数采用整数格式（`#,##0` 或 `0`）。
3. 依据指南 p.1 与 `Lab/Session 3` Slide 8，**不在 Power Query 中过滤行、合并外部网页表或删除负值**；所有字段名称保持原样，避免破坏已有 `Scatter*` 度量值引用。

### `TRANSACTIONS` 表 11 个字段及起始模型属性

| # | Field Name（官方 Table 1） | 官方业务含义（指南 p.3） | 模型类型与显示约定 | 默认汇总设置 | 主要用途（Problems） | 当前核实状态 |
|---|---|---|---|---|---|---|
| 1 | `CITY` | Merchant's city | Text | `Don't summarize` | P7 区域集中度探索（非地图） | M1 已读取模型元数据 |
| 2 | `CATEGORY` | Merchant's category | Text | `Don't summarize` | P2, P3, P4 (`AIRLINES`), P6 散点分组, P7 | 精确匹配 `AIRLINES` |
| 3 | `COUNTRY` | Merchant's country (`US` / `INT`) | Text | `Don't summarize` | 区分境内/境外交易；Page 7 筛选器 | 模型取值 `USA`、`INT` |
| 4 | `DATE` | Bank posting date (may lag occurrence by days) | DateTime（显示为日期） | `Don't summarize` | P4 明细, P5 `2017-07-01..2018-06-30`, P7 趋势 | 2017-03-01 至 2018-11-30 |
| 5 | `EMPID` | Unique employee ID | Text | **`Don't summarize`** | P1 持卡人计数, P4, P5, P7 持卡人行为 | 模型为文本，已设不汇总 |
| 6 | `MERCHANT` | Merchant name charging the card | Text | `Don't summarize` | P4 右侧明细表, P7 商户集中度与议价 | M1 已读取模型元数据 |
| 7 | `STATE` | Merchant's state | Text | `Don't summarize` | P7 非地图州别对比 | 含国际特殊编码（指南 p.3） |
| 8 | `TRANSACTION NUMBER (T#)` | Unique transaction identifier | Text | **`Don't summarize`** | P4 右侧明细表, 笔数去重核验 | 49,008 个唯一且非空的交易号 |
| 9 | `TAX` | Taxes charged (sales/entertainment tax) | Double（显示两位小数） | `Sum`（仅作度量值原料） | `D2` 口径校验, P7 税费占比/免税异常 | 税额单列，显示格式仍待保存、重开 |
| 10 | `ZIP` | Merchant's city zip code | Text | **`Don't summarize`** | 辅助商户地理文本 | 保留文本与前导零 |
| 11 | `AMOUNT` | Transaction amount before tax (negative = return) | Double（显示两位小数） | `Sum`（建议改用显式度量值） | P1–P7 全部金额与退货（`< 0`）计算 | 含 898 笔负值，P1 使用税前金额 |

> [!CAUTION]
> **三个必须在动工前排除的建模与配置陷阱**：  
> 1. **P7 备用页的国家范围（D3）。** 固定布局记录 `COUNTRY IN ('USA')`。M1 在 Desktop 的钻取区看到该条件且保留所有筛选器已开启。M6 分别核查直接打开与实际钻取，并记录是否排除了 1,217 笔 INT 交易。
> 2. **数值 ID 自动求和陷阱**：拖入 `EMPID` 或 `TRANSACTION NUMBER (T#)` 到 Table 视觉对象时，必须第一时间检查字段下拉菜单确认为 `Don't summarize`，否则会算出荒谬的员工号之和（`Week_08/week8_powerBI_productsales.pdf` p.4, 9）。  
> 3. **财年边界混淆陷阱**：数据跨越 `2017-03-01` 至 `2018-11-30`，而 Problem 5 仅统计 `2017-07-01` 至 `2018-06-30`；禁止用全年或全数据集代替 2017-2018 财年。

## 五、模型关系、日期口径与页面构建顺序

### 5.1 单表模型 vs. 可选财年日期表权衡

- **基线选择（推荐）**：不改动起始 `.pbix` 的单表 `TRANSACTIONS` 拓扑。原因如下：（1）Problem 1–6 全部分析均可由单表上下文与显式 DAX 度量值（如 `DATESBETWEEN`）精确完成；（2）单表不存在多表路径歧义或 M:N 重复计数风险；（3）严格遵循指南 p.1“数据已就绪、无需提取/重构”的原则。
- **可选财年辅助表（`设计假设`，仅用于 Problem 7 时间分析增强）**：若 `Member 6` 在 Problem 7 需要展示按财年（`FY16-17`、`FY17-18`、`FY18-19`）和财年月份（`Jul`–`Jun`）排序的连续折线图或对比切片器，可通过 `Modeling -> New table` 创建计算表 `DimDate_FY`（`CALENDAR(DATE(2017,3,1), DATE(2018,11,30))`），并建立 `DimDate_FY[Date]` (`1`) → `TRANSACTIONS[DATE]` (`*`) 单向关系。**一旦引入，必须复测 Problem 1–6 所有页面数字与切片器交互零变化**。

### 5.2 页面与对象构建顺序（对应 `Member 1`–`8` 流水线）

1. **基线冻结（`Member 1`）**：复制原始 `.pbix` 至个人副本，在 Windows Power BI Desktop 打开 `Model View` 与 `Data View`，查清 `D1`–`D3`，设置 `EMPID`/`T#`/`ZIP` 为 `Don't summarize`，导出聚合校验 CSV 给 `Member 2`，冻结 `v0_Baseline_Inspected.pbix`。
2. **口径与基准锁定（`Member 2`，macOS）**：基于 `Member 1` 导出的摘要数据与指南示例，用 Excel/Python 完成独立对账表，发布 `KPI_Calculation_Spec.md`。
3. **Pages 0–2 构建（`Member 3`）**：在 `v0` 副本上完成 Problem 1（4 Cards）、Problem 2（Table 降序）、Problem 3（Table 按笔数降序）。
4. **Pages 3–4 构建（`Member 4`）**：在 `v0` 副本上完成 Problem 4（航空退货 `>=3` 员工 Table + 明细下钻 Table，确保左表点击正确筛选右表且右表默认显示全量或提示选择）与 Problem 5（新建 `OVERSPENT` 度量值，过滤 FY17-18 且 `OVERSPENT > 0` 并降序）。注意 Problem 4 右侧明细表应核实 `Edit interactions` 为 **Filter**（而非仅 Highlight）。
5. **Page 5 审计与撰写（`Member 5` + `Member 2`）**：核验 `Problem 6 Analysis` 散点图保留 `ScatterNumberTransactions >= 100` 且公式与 P3 一致，填入 `Member 2` 经核对的 `<=600` 词洞察。
6. **Pages 6–7 探索与撰写（`Member 6` + `Member 2`）**：审计并决定 Page 7 `COUNTRY IN ('USA')` 筛选器去留（若保留需在标题/文本明确标出仅含美国交易，若分析全量则显式清除），构建 Problem 7 交互图表与切片器，填入 `<=600` 词发现文本。
7. **单文件集中集成与终验（`Member 7` → `Member 8`）**：`Member 7` 将经复核的度量值与页面统一整合进 `GroupNo_dataanalytics.pbix`（禁止多人同时编辑同一 `.pbix`）；`Member 8` 在另一台 Windows 电脑执行 `U01`–`U12` 验收。

## 六、开发样例与已知基准/手算期望

Power BI 作业使用真实全量数据集（无自编小样本），因此“期望表”由**指南明确给出的基准值**与**待桌面端导出的独立验算项**两部分构成：

### 6.1 官方指南已给出的硬基准（必须 100% 精确命中）

1. **Problem 1 全量 KPI 基准（指南 p.4 嵌入式截图）**：
   - `Total Number of Transactions`: **`49008`**（即 `49,008` 笔）
   - `Total ($) Amount Spent`: **`6,876,303.63`**
   - `Average ($) Amount Spent per Transaction`: **`140.31`**（手算复核：`6,876,303.63 / 49,008 = 140.3098194...`，四舍五入两位小数精确等于 `140.31`）
   - `Total Number of Cardholders`: **`464`**（即 464 个唯一 `EMPID`）
2. **Problem 4 航空退货（`>= 3` 笔负金额）基准（指南 p.5 嵌入式截图）**：
   - 左表（`EMPID | NUMBER OF TRANSACTIONS`）全部合格员工与退货笔数：
     - `EMPID 348` → **`20`** 笔
     - `EMPID 362` → **`6`** 笔
     - `EMPID 198` → **`3`** 笔
   - 右表（选中 `EMPID = 198` 时的下钻明细）：
     - `T# 9124` | `AMERICAN AIRLINES` | `6/29/2017` | **`-181.79`**
     - `T# 33878` | `UNITED AIRLINES` | `5/14/2018` | **`-2,005.21`**
     - `T# 33879` | `UNITED AIRLINES` | `5/14/2018` | **`-1,930.21`**
   - *手算观察*：注意 `EMPID 198` 的 `6/29/2017` 位于 `FY16-17`，`5/14/2018` 位于 `FY17-18`，证明 Problem 4 统计的是**全数据集**而非仅 FY17-18！

### 6.2 独立复算期望检查表

| 检查项 | 官方基准或独立验算逻辑 | 当前状态 |
|---|---|---|
| Problem 1 四张 Card | `49,008`、`6,876,303.63`、`140.31`、`464`。税前对应示例，含税为 `6,906,588.47`。 | M1 桌面查询与源行复算一致，待 M2、M8 签收 |
| Problem 2 & 3 类别汇总 | P2 按 D2 核实的支出口径与 P1 对账，按总额降序。P3 按 `CATEGORY` 独立核对税前 `SUM(AMOUNT)`、交易笔数和税前笔均额，按笔数降序。全量类别笔数合计 `49,008`，仅在税口径相同时才将 P3 金额与 P1 对齐 | `待核实（由 Member 2 用导出 CSV 独立重算校验）` |
| Problem 4 航空退货下钻 | 左表仅显示 `348 (20)`、`362 (6)`、`198 (3)` 共 3 人；点击 `198` 时右表精确显示上述 3 笔（合计 `-4,117.21`） | 官方样本已知；待 Windows 桌面端点击联动实测 |
| Problem 5 FY17-18 `OVERSPENT` | 仅取 `2017-07-01 <= DATE <= 2018-06-30`；按 `EMPID` 聚合总额 `> 50,000`；`OVERSPENT = FY总额 - 50,000`；按 `OVERSPENT` 降序 | M1 的 05b 导出与本报告复算均为 10 人，待 M2 签收 |
| Problem 6 散点图筛选 | 仅含 `ScatterNumberTransactions >= 100` 的类别；X/Y 坐标与 Problem 3 对应类别笔数与均额一致 | M1 提供内置公式，源行期望 70 个类别。M5 待核验图上点位 |
| Problem 7 词数与口径 | 自主仪表板指标与全表/`COUNTRY` 口径自洽（如保留 `'USA'`/`'US'` 筛选必须在文字明确界定范围）；P7 全部页面的解释文字合计 `<= 600` | 待 `Member 6` 与 `Member 2` 产出后由 `Member 8` 核查 |

## 七、DAX 度量值与计算规范（M01–M11）

### 7.1 M1 桌面查询确认的内置度量值

- `ScatterAverageAmount = AVERAGE(TRANSACTIONS[AMOUNT])`，对应散点图纵轴。
- `ScatterNumberTransactions = COUNT(TRANSACTIONS[TRANSACTION NUMBER (T#)])`，对应横轴及至少 100 笔的门槛。
- `Scattersumamount = SUM(TRANSACTIONS[AMOUNT])`，用类别税前总额着色。

### 7.2 核心业务度量值（Problems 1–5 必备）

> 可在 `TRANSACTIONS` 或组内选用的 `_Measures` 中保存显式度量。当前基线下 P1、P2、P3、P5 用税前 `SUM(AMOUNT)`。P3 笔均用税前总额除以对应交易笔数。M2 按同一范围独立复算。

#### M01 `Total Transactions`
```dax
Total Transactions =
COUNTROWS ( TRANSACTIONS )
```
*(M1 源行导出有 49,008 个唯一且非空的 T#，在本基线上 `COUNTROWS` 与交易号计数一致。)*

#### M02 `Total Amount Spent`（税前）
```dax
Total Amount Spent =
SUM ( TRANSACTIONS[AMOUNT] )
```

#### M03 `Average Amount per Transaction`
```dax
Average Amount per Transaction =
DIVIDE ( [Total Amount Spent], [Total Transactions] )
```
*(说明：使用 `DIVIDE` 避免分母为 0 报错；在全表上下文下 `6,876,303.63 / 49,008 = 140.31`。)*

#### M04 `Total Cardholders`
```dax
Total Cardholders =
DISTINCTCOUNT ( TRANSACTIONS[EMPID] )
```

#### M05 `Airline Return Transactions`（用于 Problem 4）
```dax
Airline Return Transactions =
CALCULATE (
    [Total Transactions],
    TRANSACTIONS[CATEGORY] = "AIRLINES", -- 精确匹配 M1 导出的类别
    TRANSACTIONS[AMOUNT] < 0
)
```
*(说明：Problem 4 左表放入 `EMPID` 与 `Airline Return Transactions`，并在左表的 Visual-level filter 设置 `Airline Return Transactions >= 3`。右表放入 `TRANSACTION NUMBER (T#)`、`MERCHANT`、`DATE`、`AMOUNT`，并在右表的 Visual-level filter 设置 `CATEGORY = "AIRLINES"` 且 `AMOUNT < 0`，确保点击左表某个 `EMPID` 时右表只列出该员工符合条件的航空退货明细，而非混入其普通航空消费。)*

#### M06 `FY17_18 Total Spent`（用于 Problem 5）
```dax
FY17_18 Total Spent =
CALCULATE (
    [Total Amount Spent],
    DATESBETWEEN (
        TRANSACTIONS[DATE],
        DATE ( 2017, 7, 1 ),
        DATE ( 2018, 6, 30 )
    )
)
```
*(说明：显式锁死 2017-2018 财年边界 `2017-07-01` 至 `2018-06-30`，避免依赖报表外部切片器而误算其他财年。)*

#### M07 `OVERSPENT`（官方强制要求自建度量值，指南 p.5；`Lab/Session 3` Slide 13）
```dax
OVERSPENT =
VAR _FYSpend = [FY17_18 Total Spent]
RETURN
    IF (
        HASONEVALUE ( TRANSACTIONS[EMPID] ) && _FYSpend > 50000,
        _FYSpend - 50000,
        BLANK ()
    )
```
*(说明：加入 `HASONEVALUE(TRANSACTIONS[EMPID])` 可防止总计行错误用“全公司总额减 5 万”充当合计；如希望总计行显示所有超标员工超额总和，可改用 `SUMX(VALUES(TRANSACTIONS[EMPID]), VAR _s = [FY17_18 Total Spent] RETURN IF(_s > 50000, _s - 50000, 0))` 并在表格设置 Visual filter `OVERSPENT > 0`。两方案均需在桌面端检验表格总计行表现并按 `OVERSPENT` 降序排列。)*

### 7.3 Problem 7 探索性扩展度量值（`M08`–`M11`，均为 **`设计假设`**）

以下度量值仅供 `Member 6` 在 Problem 7 挑选最契合发现的指标，非官方硬性指定公式：

#### M08 `Total Tax` & `Effective Tax Rate`
```dax
Total Tax = SUM ( TRANSACTIONS[TAX] )

Effective Tax Rate =
DIVIDE ( [Total Tax], SUM ( TRANSACTIONS[AMOUNT] ) )
```

#### M09 `Gross Return Amount` & `Return Transaction Count`
```dax
Gross Return Amount =
CALCULATE ( SUM ( TRANSACTIONS[AMOUNT] ), TRANSACTIONS[AMOUNT] < 0 )

Return Transaction Count =
CALCULATE ( [Total Transactions], TRANSACTIONS[AMOUNT] < 0 )
```

#### M10 `Return Rate %`
```dax
Return Rate % =
DIVIDE ( [Return Transaction Count], [Total Transactions] )
```

#### M11 `International Spend Share %`（M1 已核实 `'INT'` 取值）
```dax
International Spend Share % =
DIVIDE (
    CALCULATE ( [Total Amount Spent], TRANSACTIONS[COUNTRY] = "INT" ),
    [Total Amount Spent]
)
```

## 八、数据质量校验、筛选交互边界与防错控制

依据课程 Week 3（Input / Process / Output 控制）与 Week 4（EUC 测试与文档化），下表定义 Power BI 实施过程中必须执行的防错与测试边界（详细验收用例 `U01`–`U12` 见 `03`）：

1. **输入与数据基线控制（`Member 1` 负责）**：
   - 验证 `COUNTROWS(TRANSACTIONS) = 49,008`、`DISTINCTCOUNT(EMPID) = 464`、`MIN(DATE)` / `MAX(DATE)` 在 `2017-03-01` 至 `2018-11-30` 之间。
   - 检查 `TAX` 是否存在异常负值或空值、`AMOUNT = 0` 的行是否存在、`COUNTRY` 与 `CATEGORY` 的精确字符串值（解决 `D3`）。
   - 严禁在 Power Query 中静默删除负金额或空值行。
2. **模型与筛选上下文控制（`Member 3`–`6` 负责）**：
   - **禁止 ID 求和**：检查所有页面表格与卡片，确认 `EMPID`、`TRANSACTION NUMBER (T#)`、`ZIP` 均设为 `Don't summarize`。
   - **页面/视觉筛选器显式审查**：
     - Page 5（Problem 6）必须保留 `ScatterNumberTransactions >= 100` 且未意外加其他时间/国家过滤。
     - Page 7（Problem 7）必须显式处理 `TRANSACTIONS.COUNTRY IN ('USA')` 筛选器（`D3`），绝不允许“未察觉有页面筛选器就在图上按全公司口径解读”。
     - Page 3（Problem 4）必须核查左表点击员工后，右表是 **Filter** 模式而非 Highlight 灰显模式，且右表同样过滤为航空退货（`CATEGORY = AIRLINES` & `AMOUNT < 0`）。
     - Page 4（Problem 5）必须核查 FY17-18 边界为闭区间 `2017-07-01..2018-06-30`，且 `OVERSPENT` 计算先按员工按财年汇总再减 `50,000`。
3. **输出与跨环境复核控制（`Member 7`–`8` 负责）**：
   - **独立数值复算**：Problem 1–5 全部数字需与 `Member 2` 的 Excel/Python 对账表零差异（或解释清楚四舍五入尾差）。
   - **无地图验证**：扫描最终文件实际包含的所有页面，确认不存在 `map` / `filledMap` / `azureMap` 等地图控件（`Week_08/week8_powerBI_productsales.pdf` p.5；指南 p.3）。
   - **词数控制**：按题收集全部页面的英文解释，在 Word 或脚本中分别记录 P6、P7 总词数，各题 `<= 600 words`。
   - **跨机打开验证**：`Member 8` 在另一台 Windows 电脑打开最终 `GroupNo_dataanalytics.pbix`，测试所有页面渲染、切片器、下钻与排序正常。

## 九、报表视觉规范、Problem 7 扩展方向与证据边界

为回应评分标准 `Data analysis (25)`（额外仪表板至少 **2 条有价值发现**）与 `Creative and Critical Thinking (25)`（美观可视化、易下钻/上卷、超越基础要求的创新功能），Problem 7 建议从下列 4 个直接契合指南 p.2 P-Card 管理背景的探索方向（`E1`–`E4`，均为 **`设计假设`**）中选用能支撑两条独立发现的主题。一个仪表板也可呈现两条发现，页数和选题数量按证据决定。

- **E1（P-Card 政策合规与异常交易侦测）**：围绕指南 p.1“员工虽无个人还款责任但须遵守 NASDAX 政策”与 p.2 风险控制，分析**高退货率非航空商户**、**大额拆单/接近常见审批阈值（如 `$999`/`$4,999`）消费**、**周末/节假日异常入账**或**极端税负率交易**，帮助 JJ 识别潜在政策漏洞。
- **E2（财年时间趋势与 6 月底财年结账异动分析）**：沿 `Mar 2017 – Nov 2018` 按月绘制支出与笔数趋势（叠加财年分界线），检验 6 月（财年末）是否存在“突击花钱（year-end spending spike）”或因银行入账滞后（Table 1 `DATE` 说明）导致的跨期截止性风险。
- **E3（境内 `US` vs 国际 `INT` 及州/商户集中度分析——无地图实现）**：指南 p.3 说明无需建图。组内采用堆叠柱状图、Treemap 或 Matrix 对比国内与国际支出结构、税费差异与重点商户分布（需先解决 `D3` Page 7 筛选器问题）。
- **E4（供应商整合与 P-Card 返利/议价机会）**：直接对应指南 p.2 列出的 P-Card 收益（`Vendor pricing negotiation`、`Higher rebates`、`Lower AP labor cost`），通过帕累托/Top-N 商户分析识别“笔数高但供应商分散”的类别，为采购集中谈判提供量化依据。

**视觉与交互抛光原则**：统一使用 `1280×720` 画布与简洁一致的配色（对齐起始 `.pbix` 主题 `CY18SU07` 或清爽商务配色），每页设置清晰的标题文本框、数字单位与对齐方式；在 Problem 7 加入实用切片器（如 `CATEGORY`、`COUNTRY`、月份）或钻取提示（Tooltip），同时避免堆砌毫无解释力的花哨图表。

**证据边界声明**：本蓝图中所有关于 `TRANSACTIONS` 精确行数（除指南明确公布的 Problem 1/4 数字外）、列存储类型、已有 `Scatter*` 度量值公式以及 Problem 5 超标员工名单的判断，均以 Windows Power BI Desktop 实测与 `Member 2` 独立验算为准；任何 AI 自动生成的 DAX 或分析句段若未经过数据核对，均不得直接写入交付文件。

**课程与官方技术参考**：
- `Assignment_3/Group Project Assignment 3 - MS POWER BI.pdf`（pp.1–6）、`Grading Rubrics Assignment 3 - MS POWER BI.pdf`（p.1）、`Lab/Session 3 - Lab slides [BUSI2111].pdf`（Slides 1–19）。
- `Week_08/Week 8 - Lecture slides [BUSI2111].pdf`（Slides 4–30）与 `Week_08/week8_powerBI_productsales.pdf`（pp.1–11）。
- 官方 DAX 参考（仅作语法核实依据，不保证特定版本环境免测通过）：[`DATESBETWEEN`](https://learn.microsoft.com/en-us/dax/datesbetween-function-dax)、[`CALCULATE`](https://learn.microsoft.com/en-us/dax/calculate-function-dax)、[`DIVIDE`](https://learn.microsoft.com/en-us/dax/divide-function-dax)、[Power BI 汇总设置（Don't summarize）](https://learn.microsoft.com/en-us/power-bi/create-reports/service-aggregates)。
