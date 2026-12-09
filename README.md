# BUSI2111 CW3｜八位组员协作总入口

本仓库用于 **八位组员按固定角色分支协作完成 Assignment 3 Power BI 作业**。每位组员及其所用 AI 在本人分支交付、复核并回传固定提交链接；`main` 保存官方原件、共享规则及已接收成果。本机 Codex／Antigravity 工作树只是辅助准备资料，不是八位组员之间的交接通道。

## 组员从这里开始

1. 读 [00 总览与待核实清单](00_先读我_总览与待核实清单.md)，确认 D1–D5 及本人角色。真实姓名与角色对应关系尚待团队确认，不能把拟议分工写成已认领。
2. 读 [03 八人分工 SOP](03_八人傻瓜式分工SOP与AI_Prompt手册.md) 的本人章节，按 [AGENTS.md](AGENTS.md) 查固定分支、交付目录和主动交接流程。[02 Power BI 蓝图](02_最终版PowerBI架构蓝图与技术规范.md) 是当前工作口径，未实测部分保持待核实。
3. 克隆仓库，切换本人分支。例如 M5：

   ```bash
   git clone https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3.git
   cd BUSI2111-AIS_CW_3
   git fetch origin
   git switch role/M5
   git pull --ff-only origin role/M5
   python -X utf8 handoff_logs/query_logs.py --check --summary
   ```

4. 在本人 `workspaces/R*_*/` 目录保存工作副本、截图、导出数据、交接计划与回执。接收他人交付时从指定 GitHub 提交下载并核对 SHA-256；`.pbix` 不由 Git 自动合并。每轮实质修改追加 SQL 日志并校验；经本机成员确认后才提交推送。
5. 依 [交接模板](workspaces/HANDOFF_TEMPLATE.md) 向对应成员主动发出任务。接收方在本人角色分支完成并回传结果链接；发起方核对回执、记录采纳或补测并结案。M7 负责单文件集成，M8 负责另一台 Windows 电脑的独立终验。

## 给每位组员的 AI 助手

打开 [CW3 AI 接入教程](AI_AGENT_ONBOARDING.md)：本地 AI 可直接使用其中的统一启动指令，网页版 AI 按教程粘贴本人 SOP、工作口径和固定提交的交接输入。每位组员填自己的编号与 `role/MX` 分支；无论使用哪种 AI，都在本人目录工作，由组员确认发布与转发。教程按 CW2 原文结构适配，改写前的 [CW2 README 原字节备份](reference/CW2_README_source_20261201.md) 单独保存。

## 当前进度

2026 年 12 月 9 日的 [Power BI 完善版](workspaces/Codex/Executive_Portal_Final/GroupNo_dataanalytics.pbix) 保留模板原工作簿路径，已在本机核对刷新、年终审计和事中监测。逐项结果见[压力测试与最终改动报告](workspaces/Codex/Executive_Portal_Final/Stress_Test_Report.md)。

GitHub 已有 `main`、八条成员分支和两条辅助分支。[M1 基线与桌面证据](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/94081a527e810a0236cf5873dcca6a48bc20de00/workspaces/R1_Baseline/Model_Baseline_Freeze.md)（`role/M1@94081a5`，`PARTIAL`）已交付数据导出与桌面查询。M2 的正式对账、M6 的 P7 钻取实测、M8 的跨机签收及 D4、D5 仍待完成。

## 文件导航

| 路径 | 用途 |
| --- | --- |
| [AGENTS.md](AGENTS.md) | 每位成员及 AI 的分支、主动交接、证据和推送规则 |
| [AI_AGENT_ONBOARDING.md](AI_AGENT_ONBOARDING.md) | 八位组员给各自本地或网页 AI 的启动教程 |
| [COLLABORATION_WORKTREE_GUIDE.md](COLLABORATION_WORKTREE_GUIDE.md) | 多机 Git 操作、二进制交付与日志查询 |
| [Assessment 3 Lab Seminar 交叉校验报告](<Assessment 3 Lab Seminar交叉校验报告.docx>) | 课堂纪要、作业原件与起始模板的逐题核对，含本次规范修订和待实测项 |
| [00 总览](00_先读我_总览与待核实清单.md) | 官方要求、D1–D5 与放行门槛 |
| [01 要求解析](01_指南深度解析与批判性对比报告.md) | CW3 要求、依据与设计取舍 |
| [02 技术蓝图](02_最终版PowerBI架构蓝图与技术规范.md) | Power BI 字段、度量值与页面工作方案 |
| [03 八人 SOP](03_八人傻瓜式分工SOP与AI_Prompt手册.md) | M1–M8 具体任务与独立复核 |
| [05 AI 边界](05_AI思考约束边界_课程对齐Prompt.md) | AI 协助与验证边界 |
| [workspaces/](workspaces/README.md) | 八人独立目录与交接模板；Agent 辅助目录另列 |
| [handoff_logs/](handoff_logs/schema.sql) | 只追加 SQL 交接日志与检查脚本 |
| [scripts/](scripts/README.md) | CW3 自动化静态核验脚本（链接、SHA-256、SQL 日志、`.pbix` 禁地图与 `<=600` 词）与 [GitHub Actions](.github/workflows/cw3-checks.yml) |
| [Assignment_3/](Assignment_3/) | Moodle 原始指南、评分标准和起始 `.pbix` |

原件还包括 `Week_07/`、`Week_08/`、`Lab/`，来源与 SHA-256 见 [source_manifest.json](source_manifest.json)。基线金额和枚举已有 M1 查询与导出证据，最终报表按 03 的用例验收。
