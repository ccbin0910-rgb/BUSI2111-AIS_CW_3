# R2｜报表导航与动作按钮点击无反应：根因取证与修复报告

- **审计对象**：`GroupNo_dataanalytics_Enhanced_Candidate.pbix`（SHA-256 `2bb50cc7...`，PBIR 2.0 格式）
- **用户提供问题截图**：
  1. `Open review queue →` 按钮处于 Power BI Desktop 画布选中状态（外框出现 8 个灰色缩放控制点）
  2. `Problem 7 Dashboard 1` 顶部位于 `Scope net USD (6,876,303.63)` 与 `Postings (49008)` 上方的 `Review queue →` 与 `Spending drivers →` 按钮

---

## 1. 一句话结论：并非文件缺失，也不是目标页断链，而是“Desktop 编辑模式机制 + 5 项按钮工程/交互缺陷”叠加

我们对 `.pbix` 内 **全部 10 页、全部 12 个 `actionButton`** 逐一拆包审查 `visual.json`、`page.json`、`pages.json` 及构建源码 `build_report.py`，并核对了画布坐标重叠与跨视觉交互表（`visualInteractions`）。结论非常明确：

1. **不是文件缺失，也不是跳转目标 ID 写错**：全部 12 个 `actionButton` 的 `visualContainerObjects.visualLink` 均包含语法合规的 `show: true`、`type: 'PageNavigation'`（11 个）或 `'Drillthrough'`（1 个），且全部目标 ID（`ReportSectionce71d85d36734170bedd`、`ReportSectionb4e3653376e3c5a40e23`、`ReportSectionfc0ac0182030085537c9`、`ReportSectioneb7d2a3f30584192b879`）均精确存在于 `pages.json`，且 **0 处画布重叠遮挡**（`overlaps = []`）。
2. **首要触发原因（Power BI Desktop 编辑视图机制）**：从你的第 1 张截图可直接看到，`Open review queue →` 周围出现了 **8 个灰色调整手柄**——这说明是在 **Power BI Desktop 编辑视图中直接左键单击**。在 Power BI Desktop 中，直接左键单击 `actionButton` **只会选中控件用于编辑排版，永远不会触发跳转**；必须按住 **`Ctrl + 左键单击`**（或先选中再按 `Ctrl + Enter`）才能执行跳转！单点直接生效仅发生在发布到 Power BI Service 的 Reading View 中。
3. **5 项真实存在的编程/配置/交互缺陷（导致按钮在 Desktop 中“看起来完全像死按钮”）**：
   - **缺陷 D2-1（零 `Ctrl+Click` 提示——致命阅卷风险）**：`build_report.py` L55–65 与 L330/479 写入的全部 12 个按钮文案与悬浮提示中**无一处写明 `Ctrl+click`**！更隐蔽的是，M6 仅把“按 `Ctrl+Enter`”写在了 GitHub 的中文 `README.md` 第 50 行，而老师批改作业时只打开提交的 `.pbix` 文件——老师直接左键点击按钮没反应，极易误判按钮损坏而在 `Functionality & Reliability` 扣分。
   - **缺陷 D2-2（缺失 `hover` / `selected` 交互态与 `outline` 边界）**：全部 12 个 `actionButton` 的 `objects.fill` 和 `objects.text` 均**只配置了 `selector: {"id": "default"}`**，且 `outline.show = false`。鼠标悬停或按下时**无任何变色、高亮或边框反馈**，视觉上完全等同于一块静态色块标签。
   - **缺陷 D2-3（`visualHeader.show = true` 干扰 28–30px 矮按钮）**：`build_report.py` L58 对包括 `actionButton` 在内的全部 83 个对象统统打开了 `visualHeader: {show: true, showTooltipButton: true, showOptionsMenu: true}`。对高度仅 28–30 px 的导航按钮而言，鼠标移近会弹出浮动的 `?` 和 `...` 视觉标题栏，既遮挡按钮上沿又把悬停焦点引向标题栏而非原生按钮动作提示。
   - **缺陷 D2-4（钻取按钮 `Open case evidence →` 缺少显式 `disabled` 视觉配置且依赖前置行选中）**：Page 8（`Review queue`）上的 `95c0c93ad1be036cd2d9` 类型为 `Drillthrough`，在用户**尚未点击上方表格中的某一行交易**之前，Power BI 会强制禁用该按钮——此时即使按 **`Ctrl + Click` 也不会有任何反应**；且其 JSON 中未显式定义 `disabled` 样式和 `Ctrl+click` 提示，用户极难察觉“需先选行再 `Ctrl+Click`”。
   - **缺陷 D2-5（导航闭环断裂：Page 5 缺失按钮 + Page 8 缺失“返回上一页”）**：
     - Pages 0–4（Problems 1–5）右上角统一有 `Open review queue →`，Pages 6–7 有 `Review queue →`，**唯独 Page 5（`Problem 6 Analysis`）无任何导航按钮**；
     - 从 Problems 1–5 点击 `Open review queue →` 进入 Page 8（`Review queue`）后，页面顶部只有 `Procurement →`（固定跳到 Page 6），**缺少 `← Back`（`type: 'Back'`）返回来源页按钮**，造成导航单向迷失。

---

## 2. 全部 12 个 `actionButton` 逐一取证审计台账

| 页面 | Visual ID | 按钮文字 | Action Type | 目标页面 ID（实际页名） | 目标存在 | 画布重叠 | 交互态（hover/press/disabled） | `visualHeader` | `Ctrl+click` 提示 | 综合诊断 |
|---|---|---|---|---|---|---|---|---|---|---|
| P0 `Problem 1` | `fe4e55f9358067b5f7fe` | `Open review queue →` | `PageNavigation` | `ReportSectionce71d85d36734170bedd` (`Review queue`) | 是 | 无 | 仅 `default`（缺失） | `true`（干扰） | **无** | Desktop 需 `Ctrl+Click`；缺悬停态与提示 |
| P1 `Problem 2` | `19abc8c4731aa161e69e` | `Open review queue →` | `PageNavigation` | `ReportSectionce71d85d36734170bedd` (`Review queue`) | 是 | 无 | 仅 `default`（缺失） | `true`（干扰） | **无** | 同上 |
| P2 `Problem 3` | `f6517dd6b218457bc8d7` | `Open review queue →` | `PageNavigation` | `ReportSectionce71d85d36734170bedd` (`Review queue`) | 是 | 无 | 仅 `default`（缺失） | `true`（干扰） | **无** | 同上 |
| P3 `Problem 4` | `f288f3d5b1c4c90eb1ac` | `Open review queue →` | `PageNavigation` | `ReportSectionce71d85d36734170bedd` (`Review queue`) | 是 | 无 | 仅 `default`（缺失） | `true`（干扰） | **无** | 同上 |
| P4 `Problem 5` | `582c60e29ff0e2599579` | `Open review queue →` | `PageNavigation` | `ReportSectionce71d85d36734170bedd` (`Review queue`) | 是 | 无 | 仅 `default`（缺失） | `true`（干扰） | **无** | 同上 |
| P5 `Problem 6 Analysis` | *（缺失）* | *无按钮* | — | — | — | — | — | — | — | 跨页导航一致性断层 |
| P6 `Problem 7 Dashboard 1` | `ff5a65d25611d0bb8993` | `Review queue →` | `PageNavigation` | `ReportSectionce71d85d36734170bedd` (`Review queue`) | 是 | 无 | 仅 `default`（缺失） | `true`（干扰） | **无** | Desktop 需 `Ctrl+Click`；缺悬停态与提示 |
| P6 `Problem 7 Dashboard 1` | `f12da10f9dfe568bf37e` | `Spending drivers  →` | `PageNavigation` | `ReportSectionb4e3653376e3c5a40e23` (`Problem 7 Dashboard 2`) | 是 | 无 | 仅 `default`（缺失） | `true`（干扰） | **无** | 同上（注意标签含双空格） |
| P7 `Problem 7 Dashboard 2` | `5c75d5ace99932ae5136` | `Review queue →` | `PageNavigation` | `ReportSectionce71d85d36734170bedd` (`Review queue`) | 是 | 无 | 仅 `default`（缺失） | `true`（干扰） | **无** | 同上 |
| P7 `Problem 7 Dashboard 2` | `231225c286851f8fc39d` | `←  Procurement review` | `PageNavigation` | `ReportSectionfc0ac0182030085537c9` (`Problem 7 Dashboard 1`) | 是 | 无 | 仅 `default`（缺失） | `true`（干扰） | **无** | 同上 |
| P8 `Review queue` | `95c0c93ad1be036cd2d9` | `Open case evidence →` | `Drillthrough` | `ReportSectioneb7d2a3f30584192b879` (`Case evidence`, 绑定 `Review cases[Txn ID]`) | 是 | 无 | 仅 `default`（缺失 `disabled`） | `true`（干扰） | **无** | 未选行时强制禁用；选中行后需 `Ctrl+Click` |
| P8 `Review queue` | `ed7f3d274943961f03a8` | `Procurement →` | `PageNavigation` | `ReportSectionfc0ac0182030085537c9` (`Problem 7 Dashboard 1`) | 是 | 无 | 仅 `default`（缺失） | `true`（干扰） | **无** | 缺少 `← Back` 返回来源页 |
| P9 `Case evidence` | `f616e71ba06cef4ad0b7` | `Back to review queue` | `PageNavigation` | `ReportSectionce71d85d36734170bedd` (`Review queue`) | 是 | 无 | 仅 `default`（缺失） | `true`（干扰） | **无** | 同上；建议明确 `Ctrl+click` |

---

## 3. 可执行修复方案与落地产物

我们编写了自动化 PBIR 修复与增强脚本 **`build_r2_r5_enhanced_pbix.py`**，在不改动任何底层 `DataModel` 与官方题面计算逻辑的前提下，针对全部按钮执行以下 6 项修复并输出独立可验证的 `.pbix` 副本：

1. **统一开启清晰的 `Ctrl+click` 操作指引**：
   - 将全部 12 个按钮的 `visualLink.tooltip`（以及 Drillthrough 按钮的 `enabledTooltip` / `disabledTooltip`）升级为明确前置引导：
     - 普通页面导航按钮：`"Ctrl+click in Desktop (click in Web) to open ..."`
     - 钻取按钮启用态：`"Ctrl+click in Desktop to drill into the selected transaction's evidence & related postings."`
     - 钻取按钮禁用态：`"First click one transaction row in the queue table below, then Ctrl+click here to open its evidence."`
   - 同步在 `Review queue` 页面的提示条更新引导文案（严格保持 P7+Review 总词数 `<= 600`）。
2. **关闭所有导航按钮上的干扰性 `visualHeader`**（`visualHeader.show = false`），消除 28–30 px 按钮悬浮时弹出的 `?` / `...` 覆盖遮挡，让原生按钮 Action Tooltip 直接清晰呈现。
3. **补全全部按钮的 4 种交互视觉态**（`default`、`hover`、`selected`、`disabled`）与轻量圆角边框（`outline.show = true`）：
   - 琥珀类操作按钮（`#FFF1D5` / `#784B12`）：悬停加深至 `#FDE0A8` + 细边框 `#C88A2E`，按下 `#F7CD7A`；
   - 青绿类导航按钮（`#E2F0EC` / `#12685E`）：悬停加深至 `#C8E5DD` + 细边框 `#12685E`，按下 `#AED8CC`；
   - 钻取按钮禁用态（`disabled`）：明确置灰填充 `#EDF2F5` + 灰字 `#8A99A4` + 灰边框 `#D0DBE2`，一眼区分“未选行不可用”与“选行后可点”。
4. **移除 `PageNavigation` 按钮上冗余的 `enabledTooltip` 字段**，仅在 `Drillthrough` 按钮上成对使用 `enabledTooltip` / `disabledTooltip`，对齐 Power BI 原生 PBIR 规范。
5. **修复导航闭环**：在 `Page 8 (Review queue)` 顶部新增 `← Back`（`type: 'Back'`）原生返回按钮，让用户从 Problems 1–5 任一页面跳入 `Review queue` 后均可一键 `Ctrl+Click` 返回原页面；同时在综合增强版中可为新增创新页建立完整双向 `PageNavigation` 入口。
6. **保留两种隔离交付副本供小组灵活选用**：
   - **`GroupNo_dataanalytics_R2_ButtonsFixed.pbix`**：仅做 R2 按钮与返回导航修复，保留原有 10 页及全部基线内容；
   - **`GroupNo_dataanalytics_Combined_R2_R5_Candidate.pbix`**：包含 R2 按钮修复 + R5 新增 2 张无损 Critical Thinking 独立分析页。

> **重要实测边界说明（遵守 `AGENTS.md`）**：上述修复已完成 PBIR JSON 结构、目标 ID、无重叠坐标与基线零漂移静态校验；在 Power BI Desktop 界面中实际按住 `Ctrl + 左键点击` 每个按钮测试跳转属于 **GUI 人工实测项（`PARTIAL / 待 Desktop 人工点击复测`）**，请你在 Power BI Desktop 中打开修复版后按住 **`Ctrl`** 点击验证一次即可闭环。
