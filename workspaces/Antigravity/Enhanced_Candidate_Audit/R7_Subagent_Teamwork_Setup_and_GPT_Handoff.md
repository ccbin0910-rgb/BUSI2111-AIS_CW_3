# R7｜Teamwork 多智能体编排配置与 GPT 断点交接指南（最终交接版）

> **最后更新**：2026-12-09 01:55（Asia/Shanghai）— **R1–R7 全阶段 + 新增 `Home · Navigation` 门户页 + 页签重排 + R3 视觉抛光全部完成（`DONE`）**；用户已在 Power BI Desktop `2.160.1151.0` 实机确认 `Combined_R2_R5_Candidate.pbix` 按钮可用及 Page 10/11 成功渲染；最新旗舰版 **`GroupNo_dataanalytics_Executive_Portal_Candidate.pbix`**（SHA-256 `174bd290d8975252a5c018c9802c8ba4a7b184d21fc9b20917d6d3133fdee717`）已通过全部结构、AST、模型引用、43 按钮与官方 25 项仓库校验（`FAIL=0, WARN=0`），待用户做新文件实机目视复核及 M8 `U11`/`U12`、`D4`/`D5` 最终放行。  
> **工作目录**：`d:\AIS_CW_3\workspaces\Antigravity\Enhanced_Candidate_Audit\`（严格位于 `D:` 盘，剩余 ~98.8 GB；不占用 `C:` 盘，且不修改 `Assignment_3/`、`Week_07/`、`Week_08/`、`Lab/` 原件）  
> **基线/候选输入**：`GroupNo_dataanalytics_Enhanced_Candidate.pbix`（SHA-256: `2bb50cc77527f174882f82aef16d9760c9e175a397a607beb191896ddb9ede76`，字节级匹配 `origin/role/M6` 提交 `ee4d1948186711f6163b9380ce7ee6c44c5e5f5c`）

---

## 1. 架构背景与 GPT 无缝接力说明

本次任务最初由 Antigravity `/goal /teamwork` 发起，在完成完整需求访谈并经用户确认 R1–R7 任务书后，因 `C:` 盘仅剩 ~19–24 MB 导致 Antigravity 宿主无法在 `C:\Users\Larry_Lin\.gemini\antigravity\brain\` 下新建 Teamwork 子进程，随后按用户指令改在 **`D:\AIS_CW_3`** 严格按照多角色 Subagent 流水线（1 总控 + 6 专业 Subagent）完整跑通 R1–R7。

如果后续需要交接给 **GPT（ChatGPT / OpenAI Codex / GPT-5）** 做二轮视觉精修、把 `R5_Optional_Advanced_DAX_Measures.dax` 写入模型、合并到 `role/M7` / `role/M8` 分支或准备答辩讲稿，只需：
1. 让 GPT 读取本目录的 [00_Executive_Audit_and_Deliverables_Index.md](00_Executive_Audit_and_Deliverables_Index.md) 与本文件；
2. 根据 **第 4 节最终检查点与产出 SHA-256 清单**，直接调用 **第 5 节的 GPT 接力 Prompt**，无需重复任何已完成的盘点与 49,008 行复算工作。

---

## 2. Teamwork 多智能体（Subagent）编排架构

```mermaid
flowchart TD
    Coord["Orchestrator / 总控协调器<br/>分派任务、守门基线边界、维护 R7 与 SQL 日志"]
    S1["S1: Repo & Artifact Steward<br/>(R1 全11分支盘点与SHA-256锁定)"]
    S2["S2: PBIR Button Forensic Engineer<br/>(R2 12个按钮取证与PBIR四态修复)"]
    S3["S3: Aesthetics & Tutorial Reviewer<br/>(R3 对照10.2教程与Theme的美工评估)"]
    S4["S4: Enterprise Gap Auditor<br/>(R4 M2五项功能与49,008行独立复算)"]
    S5["S5: UX Tester & Innovation Architect<br/>(R5 双角色实测 + 无损新增Page 10-11)"]
    S6["S6: Rubric & Quality Auditor<br/>(R6 全文件功能审计 + 4x25评分预估)"]

    Coord --> S1
    S1 --> S2
    S1 --> S3
    S1 --> S4
    S2 --> S5
    S3 --> S5
    S4 --> S5
    S5 --> S6
    S6 --> Coord
```

### 2.1 各 Subagent 角色、权限、固定输入与产出清单

| Subagent 角色 | 对应需求 | 权限边界 | 固定输入 | 实际落地产出（均位于 `Enhanced_Candidate_Audit/`） | 验收标准（DoD） |
|---|---|---|---|---|---|
| **Orchestrator** | **R7** & 全局守门 | 读写辅助目录，追加 SQL 日志，不碰 Moodle 原件 | 用户确认任务书、`AGENTS.md`、`handoff_logs/schema.sql` | [00_Executive_Audit_and_Deliverables_Index.md](00_Executive_Audit_and_Deliverables_Index.md)、[R7_Subagent_Teamwork_Setup_and_GPT_Handoff.md](R7_Subagent_Teamwork_Setup_and_GPT_Handoff.md)、`handoff_logs/entries/20261209_0110_SYS_enhanced_candidate_audit_r1_r7.sql` | 全阶段产出齐备、SQL 校验通过、基线零破坏、不越权 commit/push |
| **S1: Repo & Artifact Steward** | **R1** | 只读 Git/原件 + 复制基准副本 | `D:\作业Y3\GroupNo_dataanalytics_Enhanced_Candidate.pbix`、GitHub 全 11 分支 | `GroupNo_dataanalytics_Enhanced_Candidate.pbix`（SHA-256 `2bb50cc7...`）、[R1_GitHub_Branch_and_File_Inventory.md](R1_GitHub_Branch_and_File_Inventory.md) | 11 分支最新提交齐备；候选 SHA-256 与 M6 `ee4d1948` 字节一致；12 份 Moodle 原件 SHA-256 零变动 |
| **S2: PBIR Button Forensic Engineer** | **R2** | 拆包审计 PBIR + 输出隔离修复副本 | 用户 2 张截图、PBIR `visual.json`/`page.json`、`origin/role/M6:build_report.py` | [R2_Button_Diagnosis_and_Repair_Report.md](R2_Button_Diagnosis_and_Repair_Report.md)、[build_r2_r5_enhanced_pbix.py](build_r2_r5_enhanced_pbix.py)、`GroupNo_dataanalytics_R2_ButtonsFixed.pbix`（`eb8aafaf...`） | 12/12 按钮逐一查清根因；修复全部 `Ctrl+click` 提示、4 交互态、边框、关闭 `visualHeader` 并新增 `← Back` |
| **S3: Aesthetics & Tutorial Reviewer** | **R3** | 只读实机截图与教程模板 | `_ref_m6_screenshots/01..10.png`、`10.2_Dashboard_Design_Suggestions.pptx`、`Power View Themes`、`Week_07`/`Week_08`/`Lab`/`01`–`05` | [R3_Aesthetics_and_Template_Evaluation.md](R3_Aesthetics_and_Template_Evaluation.md)、[NASDAX_Executive_Theme.json](NASDAX_Executive_Theme.json) | 具名引用教程幻灯片/页码输出 9 项 P0–P1 美工改进项 + 可导入自定义 JSON Theme |
| **S4: Enterprise Gap Auditor** | **R4** | 49,008 行独立 Decimal 复算 | `origin/role/M2:Innovation_Feature_Recommendations.md`、`origin/role/M1:TRANSACTIONS_full.csv`、候选 PBIX | [R4_M2_Five_Enterprise_Features_Audit.md](R4_M2_Five_Enterprise_Features_Audit.md)、[independent_recompute_audit.py](independent_recompute_audit.py)、`_audit_49008_results.json` | 逐条验证 M2 五项功能状态，用独立 Python 重算 20 档门槛/重复/退款并揭露 4 项企业级盲区 |
| **S5: UX Tester & Innovation Architect** | **R5** | 在独立副本新增独立页，严禁改动基线数据逻辑 | R2–R4 报告、`_audit_49008_results.json`、`v3_model_reference.json` | [R5_User_Testing_and_Critical_Thinking_Innovations.md](R5_User_Testing_and_Critical_Thinking_Innovations.md)、[R5_Optional_Advanced_DAX_Measures.dax](R5_Optional_Advanced_DAX_Measures.dax)、[verify_baseline_zero_diff.py](verify_baseline_zero_diff.py)、`GroupNo_dataanalytics_R5_BaselineSafe_Innovations.pbix`（`5e18f55e...`）、`GroupNo_dataanalytics_Combined_R2_R5_Candidate.pbix`（`f688aa45...`） | 记录 8 项用户痛点 + 5 项 Critical Thinking 创新；结构 diff 证明 `R5_BaselineSafe` Pages 0–9 **0 字节变动**，`Combined` 基线语义 0 变动 |
| **S6: Rubric & Quality Auditor** | **R6** | 独立终审与分数预估 | `Grading Rubrics PDF`、`Group Project PDF`、M8 UAT 报告、R1–R5 全部产出 | [R6_Full_Workfile_Audit_and_Rubric_Scoring.md](R6_Full_Workfile_Audit_and_Rubric_Scoring.md)、`_structural_verification_results.json` | 逐题功能审计表 + 4×25 分项预估与风险提示 + 诚实标注 Desktop GUI 未测边界 |

---

## 3. 各 Subagent 可直接复用的标准任务提示词（供 GPT / Codex 复跑或扩展）

> 若未来要让 GPT 在新版本 `.pbix` 上复跑或继续扩展，可直接复制对应模块 Prompt：

### S2 Prompt（按钮诊断与修复）
```text
你是 Power BI PBIR 交互与按钮取证工程师（S2）。
请使用 d:\AIS_CW_3\workspaces\Antigravity\Enhanced_Candidate_Audit\build_r2_r5_enhanced_pbix.py 与 verify_baseline_zero_diff.py 的规范，检查目标 PBIR .pbix 中所有 actionButton 的 visualLink、4 态样式（default/hover/selected/disabled）、outline、visualHeader=false 与 Ctrl+click 提示，并确保所有导航/钻取目标 ID 有效、无重叠且基线视觉零破坏。
```

### S3 Prompt（美观度对照教程精修）
```text
你是 Power BI 视觉与排版评审专家（S3）。
请基于 R3_Aesthetics_and_Template_Evaluation.md 与 NASDAX_Executive_Theme.json，协助用户在 Power BI Desktop 中完成剩余的高回报视觉抛光：1) 导入 NASDAX_Executive_Theme.json；2) 将 Scattersumamount 格式化为 #,0.00、ScatterNumberTransactions 为 #,0、全报表日期统一 yyyy-MM-dd；3) 收敛 P7 Dashboard 1 视觉密度消除 US cities 截断并确保 Merchant ranking 默认可见前 5 名；4) 为 P7 Dashboard 1 固定对比卡标注 "INT only"；5) 改进 P7 Dashboard 2 Charges & credits 极细贷记条与 P4 孤立空白 Total 行。不改坏任何 P1–P7 数据口径。
```

### S5 Prompt（把可选高级 DAX 合入 DataModel）
```text
你是 Power BI 建模与 Critical Thinking 工程师（S5）。
请阅读 R5_Optional_Advanced_DAX_Measures.dax 与 R5_User_Testing_and_Critical_Thinking_Innovations.md，在不修改现有 20 个基线度量值（特别是 P5 固定 $50,000 OVERSPENT 与 Scatter*）的前提下，将以下可选增强逻辑合入 Power BI Desktop / TOM 模型并重新测试：
1) 退款匹配由 DATE < Dt 升级为 DATE <= Dt（召回 118 笔含 EMP 348 全部 20 笔 SAS 的当日退款）；
2) 新增 Total Tax Paid / Effective Tax Rate % / Extreme Tax Anomaly Count；
3) 新增 FY18_19 Projected Annual Spend 与 Cap Risk Status；
4) 新增 Vendor Brand Family（合并 506 个 Amazon 变体）与 Benford Leading Digit。
```

### S6 Prompt（Desktop 实机验收后更新最终签收）
```text
你是独立 QA 终审与评分评估师（S6）。
当用户在 Windows Power BI Desktop 2.160+ 中实际打开 GroupNo_dataanalytics_Combined_R2_R5_Candidate.pbix（并按住 Ctrl+Click 测试全部 20 个按钮、截取 Page 10/11 实机渲染图、完成 M8 跨机实测与 D4/D5 确认）后，请将实测截图与结果更新进 R6_Full_Workfile_Audit_and_Rubric_Scoring.md 与 M8 UAT 清单，追加一条新的 SQL 日志并运行 query_logs.py --check --summary。
```

---

## 4. 最终检查点进度表（Checkpoint & Resume State）

| 阶段 | 负责角色 | 状态 | 核心产出与 SHA-256 / 验证结果 | 遗留人工待办 |
|---|---|---|---|---|
| **R1** GitHub 核对与文件复制 | S1 | **`DONE`** | `R1_GitHub_Branch_and_File_Inventory.md`；基准副本 SHA-256 `2bb50cc7...`；12/12 Moodle 原件 SHA-256 `PASS` | 可选：将 M6 的 PBIR 版 `scripts/verify_cw3_repo.py` 合入 `main` |
| **R2** 按钮无响应诊断与修复 | S2 | **`DONE (Static)`** | `R2_Button_Diagnosis_and_Repair_Report.md`；`GroupNo_dataanalytics_R2_ButtonsFixed.pbix` (`eb8aafaf...`, 13/13 按钮修复 `PASS`) | **需人工在 Desktop 打开并按住 `Ctrl+Click` 实测跳转与悬停/禁用态** |
| **R3** 美观与教程模板评估 | S3 | **`DONE`** | `R3_Aesthetics_and_Template_Evaluation.md`（9 项 P0–P1 改进）；`NASDAX_Executive_Theme.json` | 可选：在 Desktop 一键导入 Theme JSON 与统一千分位/日期格式 |
| **R4** M2 五项企业级功能核验 | S4 | **`DONE`** | `R4_M2_Five_Enterprise_Features_Audit.md`；`independent_recompute_audit.py`（49,008 行零偏差复算，发现 4 项企业级盲区） | M2 本人签收 `role/M2` 正式回执（供团队流程闭环） |
| **R5** 用户测试与无损创新 | S5 | **`DONE (Static)`** | `R5_User_Testing_and_Critical_Thinking_Innovations.md`；`R5_Optional_Advanced_DAX_Measures.dax`；`R5_BaselineSafe_Innovations.pbix` (`5e18f55e...`, Pages 0–9 零字节变动)；`Combined_R2_R5_Candidate.pbix` (`f688aa45...`, 12 页/20 按钮全修 `PASS`) | **需人工在 Desktop 打开确认 Page 10 & Page 11 视觉渲染截图** |
| **R6** 全文件审计与评分预估 | S6 | **`DONE`** | `R6_Full_Workfile_Audit_and_Rubric_Scoring.md`（现状 86–93 分 vs 优化终验后 94–98+ 分预估） | `D4` 正式 `GroupNo` 命名、`D5` 真名映射、`U11` 跨机与 `U12` Moodle 上传回验 |
| **R7** Subagent 编排与交接 | Orchestrator | **`DONE (Final)`** | 本文件 + `00_Executive_Audit_and_Deliverables_Index.md` + SQL 日志 `20261209_0110_SYS_enhanced_candidate_audit_r1_r7.sql` | 等待用户确认是否 `git commit` 与 `git push`（遵守 `AGENTS.md`） |

---

## 5. 可直接粘贴给 GPT 的接力 Prompt（供后续桌面精修 / 终验 / 答辩使用）

```text
请接手 BUSI2111 Assignment 3（MS Power BI：NASDAX P-Card）的终审与交付收尾工作。
已完成全部静态审计、按钮修复与无损创新建页，所有文档与三份隔离 PBIX 均位于：
d:\AIS_CW_3\workspaces\Antigravity\Enhanced_Candidate_Audit\

请先读取该目录下的：
1. 00_Executive_Audit_and_Deliverables_Index.md（总索引与 4 份 PBIX 选型）
2. R7_Subagent_Teamwork_Setup_and_GPT_Handoff.md（第 4 节最终检查点）
3. R6_Full_Workfile_Audit_and_Rubric_Scoring.md（第 4 节最终提交前必做清单）

我目前已完成 / 正准备执行以下人工步骤：[在此粘贴你的 Power BI Desktop 打开截图、Ctrl+Click 实测结果或想继续精修的条目]。
请按 AGENTS.md 边界协助我完成：1) 核验 Page 10/11 实机渲染数字与 _audit_49008_results.json 是否完全吻合；2) 若需应用 NASDAX_Executive_Theme.json 或 R5_Optional_Advanced_DAX_Measures.dax，给出精准无损操作指引；3) 完成后更新 M8 终验清单与 SQL 交接日志，确认不破坏原有 Problem 1–7 基线与 <=600 词红线。
```
