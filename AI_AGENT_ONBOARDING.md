# CW3｜给八位组员的 AI 助手接入教程

本页按 [CW2 教程原文备份](reference/CW2_README_source_20261201.md) 的“本地 AI／网页 AI／四条规矩”结构适配。**使用者是 M1–M8 各位组员及各自选择的 AI**；`agent/codex`、`agent/antigravity` 是资料准备分支，不能代替任何组员的 `role/M1`–`role/M8` 分支、本人验收或回执。

## 先找到自己的角色

真实姓名与角色的绑定仍待 [D5](00_先读我_总览与待核实清单.md) 确认。被分配角色后，先在 [AGENTS.md](AGENTS.md) 查固定分支和 `workspaces/R*_*/` 目录，再读 [03 八人 SOP](03_八人傻瓜式分工SOP与AI_Prompt手册.md) 中自己的章节及专属 AI Prompt。任务表述与图表口径以 [02 Power BI 蓝图](02_最终版PowerBI架构蓝图与技术规范.md) 的当前版本为工作依据；D1–D5 待核实项不得被 AI 自动定案。

| 成员 | 分支 | 主要任务 |
| --- | --- | --- |
| M1 | `role/M1` | 起始 `.pbix` 基线、D1–D3 与导出摘要 |
| M2 | `role/M2` | KPI 口径、独立对账与 P6/P7 文稿；暂拟 macOS |
| M3 | `role/M3` | Problems 1–3 |
| M4 | `role/M4` | Problems 4–5 |
| M5 | `role/M5` | Problem 6 |
| M6 | `role/M6` | Problem 7 |
| M7 | `role/M7` | 唯一 `.pbix` 集成者 |
| M8 | `role/M8` | 另一台 Windows 电脑上的独立终验 |

## 方式 A：本地 AI 助手

可用 Antigravity、Cursor、Claude Code、Windsurf、Codex 或其他能读取本地仓库的工具。组员先克隆仓库，在**非 OneDrive／iCloud 实时同步目录**打开，并切换到自己的角色分支。例如 M5：

```bash
git clone https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3.git
cd BUSI2111-AIS_CW_3
git fetch origin
git switch role/M5
git pull --ff-only origin role/M5
git status --short --branch
python -X utf8 handoff_logs/query_logs.py --check --summary
```

将下面文字发给打开仓库根目录的 AI，把 **M__、分支、目录、设备和当前交接链接**填好。它适用于每位组员，不要求全组使用同一种 AI：

```text
我是 BUSI2111 CW3 的成员 M__。我的固定分支是 role/M__，本人目录是 workspaces/R__.../；我使用的电脑和软件版本是 __。当前任务或接收的固定 GitHub 提交链接是 __。

请先确认当前 Git 分支、工作区状态和上游，再依次阅读根目录 README.md、AGENTS.md、00_先读我_总览与待核实清单.md、05_AI思考约束边界_课程对齐Prompt.md，以及 03_八人傻瓜式分工SOP与AI_Prompt手册.md 中我的章节和 02_最终版PowerBI架构蓝图与技术规范.md 的相关部分。运行 python -X utf8 handoff_logs/query_logs.py --check --summary，查看最近交接、开放阻碍和待测项；若不能运行，就只读 handoff_logs/entries/*.sql 并说明检查范围。

只在我的角色分支和本人目录协助我工作。输入从指定 GitHub 提交取得并核对文件 SHA-256；编辑 .pbix 前先复制老师原件或已签收版本，不覆盖他人的二进制文件。区分官方要求、组内方案、桌面端实测和未测；D1–D5 未确认时不得猜测为已确认，也不得把静态检查写成 Power BI Desktop PASS。

发现需要另一位成员提供文件、独立复核或决定时，主动按 AGENTS.md 写交接计划、指定接收人和固定输入版本，给我一条可直接转发的消息；不要声称已经替我转达。收到回执后核对来源和证据，记录采纳、补测或待决定并结案。每次实质修改追加一条 handoff_logs/entries/*.sql，运行校验，列出文件、实测结果和未测范围；提交推送前先让我确认。
```

AI 如发现成员填写的分支与实际检出分支不同，应先提示纠正；不得直接在 `main` 或其他成员分支保存个人交付物。

## 方式 B：网页版 AI

网页版 AI 可能无法读取本地目录或 GitHub 固定提交。组员应给它**当前版本的原文**：复制 [05 AI 边界](05_AI思考约束边界_课程对齐Prompt.md) 第三节主约束、[03 八人 SOP](03_八人傻瓜式分工SOP与AI_Prompt手册.md) 中本人专属 AI Prompt、[02 蓝图](02_最终版PowerBI架构蓝图与技术规范.md) 的相关段落，以及本次交接计划、来源提交链接、已测截图／CSV／DAX 摘录。缺任何关键输入时，要求 AI 标明待核实，不让它猜公式或数据。

可直接复制这段开场：

```text
我是 CW3 成员 M__，负责 __。以下是当前版本的 AGENTS.md 规则、05 主约束、03 本人 SOP、02 相关蓝图和固定提交的交接计划：[粘贴内容与链接]。以下是我实际在 Power BI Desktop／Excel 中得到的结果与设备版本：[粘贴截图数字、CSV 摘要、DAX 或报错]。请只据这些材料协助检查或起草，逐项标明来源、实测方法、差异和未测范围；需要其他成员时，按 CW3 的交接模板写给我的可转发任务，不能假称已经联系对方。
```

网页版 AI 生成的文本或公式要由本人在相应软件中复核。M2 可在 macOS 用 Excel／Python 做独立对账，但不能把未在 Windows Power BI Desktop 打开的 `.pbix` 标成已运行。

## 每位组员 AI 必须执行的四条规矩

1. **开工查账本与固定版本。** 运行 `python -X utf8 handoff_logs/query_logs.py --check --summary`，检查本人分支、上游、来源提交及未解事项。
2. **实质改动只追加 SQL 日志。** 在 `handoff_logs/entries/` 新建唯一命名的 `.sql`，记录 `ai_tool`、实际协助范围、依据、验证与未测项；运行 `--check --summary`，不改旧日志或共享 SQLite 缓存。
3. **跨成员依赖主动交接并收尾。** 按 [模板](workspaces/HANDOFF_TEMPLATE.md) 写清接收人、输入提交与 SHA-256、任务、验收和回传证据。由本机成员转发；接收方在本人分支回执，发起方核对后结案。`M7` 统一集成 `.pbix`，`M8` 独立终验。
4. **先列改动，再由成员决定推送。** 每轮列出文件、所在分支、实际测试状态和阻碍；经本人确认才 `commit`／`push`。未推送不得称 GitHub 已更新；未实际在 Power BI Desktop 或另一台电脑完成的测试不得写 `PASS`。

需要查询历史问题时，可让本地 AI 运行：

```bash
python -X utf8 handoff_logs/query_logs.py --sql "SELECT * FROM v_open_blockers_and_untested;"
python -X utf8 handoff_logs/query_logs.py --sql "SELECT * FROM v_latest_by_role;"
python -X utf8 handoff_logs/query_logs.py --sql "SELECT * FROM v_ai_coversheet_ledger;"
```

本教程只说明协作方法。真实成员认领、D1–D3 Power BI 桌面端验证、D4 提交要求及 D5 设备安排仍按 [00 总览](00_先读我_总览与待核实清单.md) 核实。
