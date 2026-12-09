# R3｜整体美观度评估报告（对照 GitHub 教程、模板与课程规范）

- **评估对象**：`GroupNo_dataanalytics_Enhanced_Candidate.pbix`（10 页、83 个视觉对象，SHA-256 `2bb50cc7...`）
- **实景视觉依据**：已提取并逐页目视检查 M6 实机渲染的 10 张画布截图（`_ref_m6_screenshots/01_Overview.png` 至 `10_Case_Evidence.png`）及 PBIR 内部 JSON 样式属性
- **对照基准来源**：
  1. `origin/main`（`ad0fc2ad`）`Dashboard最新教程修改/Power BI_数据可视化/课件/10.2仪表板（Dashboard）的设计建议.pptx`（Slides 3–5）
  2. `origin/main`（`ad0fc2ad`）`Dashboard最新教程修改/07 Power BI 数据交换对象/Power View Themes/`（47 套 JSON 主题，如 `Executive.json`、`Clarity.json`）及 `05 Power BI 商业模型 资料/`、`06 Power BI一些基础模板/`
  3. `origin/role/M6` `Evidence/tutorial_sources.json`（M6 此前仅读取了 7 份教程 PBIX 配置，未引入正式 JSON Theme 与 `10.2` PPTX 设计原则的完整校验）
  4. 课程原件：`Week_08/week8_powerBI_productsales.pdf`（pp.4–10）、`Week_08/week8_powerBI_reference_and_reflection.pbix`（Theme `CY22SU09`）、`Week_08/Week 8 - Lecture slides [BUSI2111].pdf`（Slides 10, 23–29）、`Lab/Session 3 - Lab slides [BUSI2111].pdf`（Slides 9–17）
  5. 组内规范：`02_最终版PowerBI架构蓝图与技术规范.md` §9、`05_AI思考约束边界_课程对齐Prompt.md`、`origin/agent/codex:关于创意与批判性思考的建议.md` §4

---

## 1. 总体评价：已达到“商务清晰”基准，但对照 GitHub 教程仍有 9 项高回报美学提升空间

当前 10 页版本相比早期默认草稿已有长足进步：全文件 0 地图控件、0 矩形坐标重叠、字体统一 `Arial`（196 处样式声明）、构建了深蓝（基准）+ 青绿（分析）+ 赭红（负向/贷记）+ 琥珀（审查规则）的语义色倾向，且 M8/M6 已消除大部分早期截断问题。

然而，逐条对照 **`10.2仪表板（Dashboard）的设计建议.pptx`（Slides 3–5）**、**`07 Power View Themes`** 及 **`01`–`05` 规范**，我们在 10 张实机渲染图中明确识别出 **9 项可大幅拉升视觉专业度与 `Creative and Critical Thinking (25)` 观感的改进空间**：

---

## 2. 对照教程与模板的逐项差距诊断表

| # | 严重级别 | 涉及页面 / 对象 | 现状问题（目视截图 + JSON 实证） | 对应教程 / 模板 / 规范依据 | 具体改进方案 |
|---:|---|---|---|---|---|
| **A1** | **高 (P0)** | **全文件主题体系** (`report.json`) | 仍沿用 2018 年起始模板 `CY18SU07`（无自定义 JSON 主题）；颜色靠逐视觉硬编码，导致出现 **4 种相近深蓝**（`#193C50`、`#203B49`、`#213C4C`、`#18384A`）、**3 种浅灰底**（`#EDF2F5`、`#EFF3F6`、`#F0F5F5`）与 **2 种浅绿底**（`#E2F0EC`、`#E4F2EF`）；全文件 `borders=0, shadows=0` 导致卡片层次扁平 | `origin/main` `07 Power BI 数据交换对象/Power View Themes/`（通过统一 JSON Theme 管理 `dataColors`、`foreground`、`tableAccent`）；`02` §9；`agent/codex` §4“所有页面使用一致颜色” | 导入统一自定义主题 **`NASDAX_Executive_Theme.json`**（已在本目录产出），锁定 4 个核心主色（Navy `#193C50`、Teal `#11696A`、Rust `#9F4428`、Amber `#C88A2E`）与 2 个中性底色（`#F4F7F9`、`#FFFFFF`），启用轻量 `1px` 卡片边框（`#DCE4EA`）与柔和阴影增强层级 |
| **A2** | **高 (P0)** | **P7 Dashboard 1** (`07_Procurement.png`) | 单页塞入 **19 个视觉对象**，严重超载：① `Merchant ranking` 柱图仅能看到前 **4 条**（看不到 Top 5 的第 5 名，必须滚动！）；② `US cities` 表中 `PEORIA HEI...`、`SAN FRANCI...` 被省略号截断；③ 顶部与中部的卡片密度极高、留白局促 | `10.2仪表板设计建议.pptx` **Slide 4**：“限定在一个屏幕可以查看的内容，太多的信息/数据会造成读者的混乱；限定仪表板包含 **3 到 5 个**关键 KPI、图表或图形” | 将 P7 D1 视觉信息密度收敛：例如合并或移除底部冗余的 `Country share of net spend` 环形图（与 P1 重复且 96.36%/3.64% 信息量低），腾出宽度给 `US cities` 消除省略号截断，并把 `Merchant ranking` 拉高至默认完整显示 **Top 5–6 条** |
| **A3** | **高 (P0)** | **P7 Dashboard 2** (`08_Spending_Drivers.png` `fd1df87431f5927e0b2b`) | `Charges and credits (USD)` 条形图将 `$416k / $277k` 正向消费与 `-$9.2k / -$16.0k` 负向贷记画在同一 0–500k 线性坐标轴上，导致红色贷记条退化成 **2–3 像素细丝**且无数据标签，读者完全无法读出贷记数值 | `10.2仪表板设计建议.pptx` **Slide 5**：“**避免太大和太小的数字出现在一个图形里，看不到太小的图形**” | 改为**带数据标签的分面板 / 双指标卡片+比例条**，或开启数据标签并补充“贷记占正额比（Credit-to-Charge %）”视图，避免量级相差 40 倍的柱子同轴压缩 |
| **A4** | **高 (P0)** | **P0 Problem 1 & P6 Dashboard 1** (`3d2b3e13f79225067057`, `5680f254ae4830677b92`) | 全报告使用了 **2 张内容完全重复的环形图（Donut Chart）** 展示 `USA 96.36% vs INT 3.64%` 的极端偏斜占比 | `10.2仪表板设计建议.pptx` **Slide 5**：“**避免使用不容易识别的图形。比如三维图形、饼图、环形图等就不容易被人理解和识别**”；`Week_08` 教程注重清晰对比 | 用 **100% 水平堆叠条形图（100% Stacked Bar）或双指标 KPI 对比卡** 替代环形图，不仅符合教程原则，还能在 P7 D1 释放 `272×183 px` 宝贵画布空间 |
| **A5** | **高 (P0)** | **全文件数字与日期格式不统一**（`01`/`03`/`07`/`08`/`09`/`10`） | ① `Scattersumamount` 无 `formatString`，导致 P7 D2 瀑布图数据标签显示 `407623.65`、`-100956.41`、**缺少千分位逗号**（与上方 `-146,680.31` 卡片冲突）；② `Total Transactions` / `ScatterNumberTransactions` 设为 `0` 而非 `#,0`，导致 P1/P3/P7 显示 `49008`、`5268`、`47791`，而 P8 显示 `4,848`；③ 日期格式割裂：P6/P7/P9 表显示 `2018/5/14`，P8 显示 `2018-05-14` | `10.2仪表板设计建议.pptx` **Slide 5**：“**确保数字容易读取，避免给出一大长串的数字**”；`02` §4（要求金额与计数统一千分位规范）；`agent/codex` §4 | 统一 `DataModel` 中 `Scattersumamount` 格式为 `#,0.00`、`ScatterNumberTransactions` 为 `#,0`（P1 的 `49008` 若为严格对齐指南截图可单独保留或说明）；全报表日期列统一格式化为 `yyyy-MM-dd` |
| **A6** | **中 (P1)** | **P5 Problem 6 Analysis** (`06_Scatter.png`) | Page 5 是 10 页中**唯一没有顶部标题栏、没有深蓝/浅绿品牌底色、没有 `Open review queue →` 导航按钮**的页面，视觉风格与前后 9 页明显割裂；且散点图未对 4 个核心异常点（Restaurants、Hotels、Airlines、Misc. Publishing）启用重点类别标签或参考中位线 | `agent/codex` §4“所有页面使用一致的标题、页面导航、颜色”；`03` §6（M5 增强交互可读性建议） | 为 P5 补齐与其他页面一致的顶部标题栏、右上角 `Open review queue →` 按钮，并在散点图保留 `>=100` 筛选与红黄渐变的前提下增加平均线（Constant/Average Reference Line）帮助肉眼划分四个管理象限 |
| **A7** | **中 (P1)** | **全文件 83 个对象强制开启 `visualHeader`**（含 12 个按钮与 16 个文本框） | 实机截图 `01_Overview.png`、`02_Category_Spend.png` 清晰可见鼠标移近时视觉标题区弹出 `?` / 漏斗 / 聚焦 / `...` 图标，**遮挡表头与 28px 矮按钮** | Power BI 交互排版最佳实践；`03` §8（视觉抛光） | 对全部 `actionButton`、页面标题 `textbox` 及装饰性元素关闭 `visualHeader`（`show: false`），仅在数据图表/可导出明细表上保留必要的导出与 `?` 帮助图标 |
| **A8** | **中 (P1)** | **卡片视觉体系混用 & 空置/孤立 Total 行**（`01`/`04`/`05`/`09`/`10`） | ① P0 使用新版 `cardVisual`（字号偏小、左对齐、厚灰框占大片留白），P6–P9 使用旧版 `card`（深色满铺居中大字），两种卡片语言割裂；② P4 两张表底部均显示**空值的孤立 `Total` 行**；③ P9 重复交易案例下底部 4 张退款核对卡片全部显示巨大空白 **`—`** 占 20% 屏幕 | `10.2仪表板设计建议.pptx` **Slide 4**：“避免没有任何解释的单一数字出现；保持视觉简洁一致” | 统一卡片视觉规范（字号居中或左对齐一致、去除过厚外灰框）；关闭 P4 无合计意义的空 `Total` 行；在 P7 D1 的 `April 2018 (83.36%)` 卡片上方标题明确写明 **`INT April 2018 cohort`**，消除与上方全公司 `Top five share (10.39%)` 的口径混淆 |
| **A9** | **中 (P1)** | **P2 & P3 右侧 220 类长条形图 + 缺少商业模型视觉技法**（`02`/`03`） | P2/P3 右侧条形图把全部 220 个类别硬塞进滚动条且长类别名严重截断（`LODGING-HOTELS,MOTELS,RESO...`）；且未利用 `05 Power BI 商业模型 资料` 中的 **ABC 帕累托累计曲线**、**红绿涨跌对比**、**Bullet Chart / 目标线** 等高分视觉语言 | `origin/main` `05 Power BI 商业模型 资料/`（`全动态ABC分析.pbix`、`TOP-N 排名矩阵.pbix`、`红绿涨跌趋势图.pbix`）；`06 Power BI一些基础模板/子弹图.pbix` | P2/P3 右侧条形图聚焦 **Top 15 / Top 20**（完整 220 类已由左侧表格承担），即可彻底消灭滚动条与文字截断；在新增 Critical Thinking 页引入目标参考线（如 `$20,833` 5 个月 `$50k` 警戒线）与颜色编码对比，对齐商业模型教程水准 |

---

## 3. 已产出的配套视觉提升件

为方便组员或 M7/M8 在 Power BI Desktop 一键应用而不破坏基线功能，本目录已同步产出：
- **[NASDAX_Executive_Theme.json](NASDAX_Executive_Theme.json)**：对齐 `07 Power View Themes` 规范的自定义 Power BI JSON 主题（在 Power BI Desktop：`View → Themes → Browse for themes` 导入即可统一全文件主色、卡片字体、表格强调色与按钮悬停态，不改任何数据或 DAX）。
- **按钮交互视觉态修复**：已在 `build_r2_r5_enhanced_pbix.py` 中直接落地至 `GroupNo_dataanalytics_R2_ButtonsFixed.pbix` 与 `GroupNo_dataanalytics_Combined_R2_R5_Candidate.pbix`（关闭按钮 `visualHeader`、补齐 `default/hover/selected/disabled` 四态与边框）。
