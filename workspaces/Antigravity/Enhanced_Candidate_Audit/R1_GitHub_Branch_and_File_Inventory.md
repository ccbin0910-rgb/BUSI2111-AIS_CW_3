# R1｜GitHub 全分支最新版本盘点与候选文件完整性校验报告

- **核查时间**：2026-12-08 / 2026-12-09（Asia/Shanghai）
- **仓库地址**：`https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3.git`
- **本地工作区**：`d:\AIS_CW_3`（全部工作文件与产出均落于剩余 ~98.8 GB 的 `D:` 盘；因 `C:` 盘仅剩 ~24–420 MB，未在 `C:` 盘存放大体积工作副本）
- **选用独立辅助工作目录**：`workspaces/Antigravity/Enhanced_Candidate_Audit/`（严格遵循 `AGENTS.md`：不冒充或覆盖 `role/M1`–`role/M8` 任一成员分支的正式签收目录，不修改 `Assignment_3/`、`Week_07/`、`Week_08/`、`Lab/` 任何 Moodle 原件）

---

## 1. GitHub 全部 11 条远程分支最新提交盘点

通过 `git ls-remote --heads origin`、`git fetch`（针对 `role/M1`–`role/M8` 与 `agent/*`）及 GitHub REST API（针对含 3.71 GB 大体积教程视频的 `main` 分支）核实全部 11 条远程分支最新状态（按提交时间降序）：

| # | 远程分支 | 最新 Commit | 提交时间（UTC） | 提交人 | 最新提交说明 | 核心交付内容 |
|---:|---|---|---|---|---|---|
| 1 | `origin/main` | `ad0fc2ad` | 2026-12-07T13:22:54Z | Benny Feng | 发布 Power BI 可视化教程与模板 | 新增 `Dashboard最新教程修改/`（981 个文件、3,712.30 MB / 3,892,626,122 字节）与 `20261207_2122_SYS_bi_tutorial_publish.sql` |
| 2 | `origin/role/M6` | `ee4d1948` | 2026-12-07T13:01:22Z | Benny Feng | Enhance report design and add transaction review workflows | **当前最新 10 页 `.pbix` 候选** `workspaces/R6_P7/Integrated_Review/GroupNo_dataanalytics_Enhanced_Candidate.pbix`（2,300,662 B）、构建与校验脚本、10 页实机截图及原生导出证据 |
| 3 | `origin/role/M2` | `478c0427` | 2026-12-07T11:46:56Z | Zixuan-Lei06 | M2: log innovation proposal handoff | **五项企业级创新建议来源** `workspaces/R2_Reconciliation/Innovation_Feature_Recommendations.md`（提交 `6b2d3882` / `478c0427`）、`KPI_Calculation_Spec.md`、`Reconciliation_Workbook.xlsx` 及 M3–M6 审阅回执 |
| 4 | `origin/role/M8` | `ac8a36f5` | 2026-12-05T09:25:31Z | Member 8 | M8: finalize P1-P5 visual polish, 220-category P2/P3 reconciliation, and post-UAT guide | 对早期 **8 页集成版**（`ee32e6a`）完成的美化候选 `GroupNo_dataanalytics_Polished_Candidate.pbix`（SHA-256 `40b53f9f...`）、U01–U11 UAT 报告与 4×25 签收指南；**尚未对 M6 12-07 的 10 页增强版运行 UAT** |
| 5 | `origin/role/M1` | `522331b9` | 2026-12-03T08:22:30Z | Codex Publisher | Verify M7 candidate on M1 Desktop and publish D3 evidence | 冻结 `TRANSACTIONS_full.csv`（49,008 行，SHA-256 `d8e6becd...`）、D1–D3 实测证据及对 M7 候选的桌面端抽检 |
| 6 | `origin/role/M7` | `ee32e6ac` | 2026-12-03T07:14:45Z | Codex Publisher | Integrate and verify the eight-page M7 Power BI candidate | 8 页集成候选 `GroupNo_dataanalytics_Candidate.pbix`；**尚未接收整合 M6 12-07 的 10 页增强版** |
| 7 | `origin/role/M5` | `19212839` | 2026-12-03T05:42:08Z | ASUS | Close empty-filter cleanup todo and restore original P6 file | Problem 6 散点图验证与 245 词英文分析 |
| 8 | `origin/role/M4` | `3d05bd81` | 2026-12-03T05:22:21Z | CW3 Member 4 | Add M4 handoff plan for independent review and integration | Problem 4（航空退货下钻）与 Problem 5（FY17-18 `OVERSPENT`） |
| 9 | `origin/role/M3` | `d95d82ca` | 2026-12-02T12:00:51Z | Member 3 (Antigravity) | Deliver M3 Problems 1-3 PBIX, P2/P3 reconciliation, and handoff logs | Problems 1–3 核心卡片与 220 类汇总表 |
| 10 | `origin/agent/codex` | `6e8c8fb4` | 2026-12-01T17:14:01Z | Aaron | docs: add creative and critical thinking suggestions | `关于创意与批判性思考的建议.md`（111 行指导意见） |
| 11 | `origin/agent/antigravity` | `01b87cf9` | 2026-12-01T08:19:23Z | Antigravity Assistant | Add CW3 automated repository checks and GitHub Actions workflow | 自动化校验脚本 `scripts/verify_cw3_repo.py` 与 CI Workflow |

> **关键发现**：本地仓库原本停留在 2026-12-01 的 `main`（`01b87cf`）。目前 GitHub 上最新的正式功能候选在 **`origin/role/M6`（`ee4d1948`）**，最新教程/模板库在 **`origin/main`（`ad0fc2ad`）**；而 `M2` 独立对账回执、`M7` 单文件正式接收及 `M8` 跨机终验针对 12-07 这份 10 页增强版均仍处于 **`NOT_RUN`** 状态。

---

## 2. 本地下载候选文件复制与 SHA-256 核验

| 项目 | 路径 / 数值 |
|---|---|
| 源文件路径 | `D:\作业Y3\GroupNo_dataanalytics_Enhanced_Candidate.pbix` |
| 复制至工作区基准只读副本 | `d:\AIS_CW_3\workspaces\Antigravity\Enhanced_Candidate_Audit\GroupNo_dataanalytics_Enhanced_Candidate.pbix` |
| 文件大小 | `2,300,662` bytes（`2.19 MB`） |
| **本地副本 SHA-256** | `2bb50cc77527f174882f82aef16d9760c9e175a397a607beb191896ddb9ede76` |
| **`origin/role/M6` (`ee4d1948`) 登记 SHA-256** | `2bb50cc77527f174882f82aef16d9760c9e175a397a607beb191896ddb9ede76`（**字节级完全一致**） |
| PBIX 内部报表格式 | **PBIR 2.0**（`Report/definition/pages/...`，无传统 `Report/Layout`；`Metadata` 显示 `CreatedFromRelease: 2026.11`，`Settings` 为 `2.160.776.0`，本机 Power BI Desktop 为 `2.160.1151.0`） |
| 内部 `DataModel` 大小 | `2,202,441` bytes（包含 `TRANSACTIONS` + `Review cases` + `Review lens` + `Review threshold` + 自动日期表，共 42 个活跃度量引用） |

---

## 3. `origin/main` (`ad0fc2ad`) 上传教程与模板目录清单

`origin/main` 新增 `Dashboard最新教程修改/` 共 **981 个文件、3,712.30 MB**（避免整包拉取占用数小时带宽，已通过 GitHub API 全量索引并精准下载关键设计课件与主题 JSON 至 `_ref_main_tutorials/`）：

| 子目录 | 文件数 | 总大小 | 本次评估关键参考 |
|---|---:|---:|---|
| `01 Power BI 可视化视觉对象和demo` | 210 | 151.18 MB | 第三方 `.pbiviz` 与示例（如 BulletChart、ChicletSlicer、Card with States） |
| `02 Power BI 商业智能应用demo` | 434 | 1,784.30 MB | 行业商业分析示例、日期表 M 代码、动态权限、总计行解决方案 |
| `03 Power BI 视觉对象和demo` | 16 | 6.86 MB | 高级统计视觉对象（Clustering、Decision Tree、Forecasting、Corrplot） |
| `04 Power BI 视觉模块插件` | 131 | 127.64 MB | Timeline、UltimateWaterfall、Bullet Chart by OKViz 等（M6 读取了其中 2 份示例） |
| `05 Power BI 商业模型 资料` | 11 | 7.40 MB | **高价值商业模型**：全动态 ABC 分析、全动态波士顿矩阵、TOP-N 排名矩阵、RFM、红绿涨跌趋势图、客户增减分析 |
| `06 Power BI一些基础模板` | 11 | 24.77 MB | **`仪表板（Dashboard）的设计建议.pbix`**、KPI Indicator、子弹图、漏斗图、脉动图 |
| `07 Power BI 数据交换对象` | 81 | 0.60 MB | **47 套官方 `Power View Themes/*.json`（含 `Executive.json`、`Clarity.json`）** + 中国地图 TopoJSON（作业禁地图，不使用） |
| `Power BI_数据可视化` | 87 | 1,609.55 MB | 47 节教学视频 + 课件（已下载解析核心课件 **`10.2仪表板（Dashboard）的设计建议.pptx`**） |

---

## 4. Moodle 原件保护确认

已确认 `Assignment_3/`、`Week_07/`、`Week_08/`、`Lab/` 全部 12 个官方原件未被修改（将在终审阶段通过 `python -X utf8 scripts/verify_cw3_repo.py` 再次全量 SHA-256 校验）。
