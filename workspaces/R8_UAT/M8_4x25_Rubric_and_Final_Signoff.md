# M8 4×25 评分预审与 Moodle 终审交件指南（`U12`｜美化定稿版）

- **依据文件**：`Assignment_3/Grading Rubrics Assignment 3 - MS POWER BI.pdf` p.1、`Lab/Session 3 - Lab slides [BUSI2111].pdf` Slide 17。
- **技术底座**：基于 `origin/role/M7` @ `ee32e6a` 交付的 `GroupNo_dataanalytics_Candidate.pbix`，经 M8 布局统一与全 8 页实机复测定稿的 [GroupNo_dataanalytics_Polished_Candidate.pbix](Polished_Candidate/GroupNo_dataanalytics_Polished_Candidate.pbix)（SHA-256 `40b53f9f33bb2cfacfcf4c5cf9e2c4213e20f6178a04cdd6c97dc4bacf057c9e`；`DataModel` 与 P6/P7 逐字节相同）。

---

## 一、`4×25` 评分维度预审对照（美化定稿版全部达标）

| 评分维度（满分 25） | 最高档要求要点 | 美化定稿版当前满足证据 | 终审状态 |
| --- | --- | --- | --- |
| **Completeness (25)** | 覆盖 Problem 1–7 全部卡片、表格、散点图与自主仪表板，无空白模板页 | 8 个页面全部完整填充（P1 对称 4 卡、P2–P5 全幅/居中 5 表、P6 散点+分析、P7 双页自主仪表板），`0` 个模板占位符 | **定稿版达标** |
| **Functionality and Reliability (25)** | 7 题全部准确、排序正确、P4 Filter 联动与 P7 切片器/导航可靠、跨机打开无报错 | P1/P4 精确命中指南基准；P2（220/220）、P3（220/220）、P5（10/10）全量与 M2 零偏差；P4 点击 `198` Filter 出 3 笔；P7 `INT`、`INT+2018/4` 及 D2 `AIRLINES` 实机交互准确；跨机 `2.160.1151.0` 打开无报错 | **定稿版达标** |
| **Data analysis (25)** | P6 散点图至少 2 条有价值洞察、P7 自主仪表板至少 2 条有价值发现，均有数据支撑且各自 `<= 600 words` | P6 `245 words`（2 条量化发现：频率 vs 总额、高笔均小总额）；P7 两页合计 `333 words`（商户集中度 `10.39%/20.61%/83.36%`、Illinois 抽样 `51.84%/38.24%`、4–6 月净降 `-$146,680.31` 双分母与航空贷记 `-$13,067.12`）；全数获 M2 `387f582` 复算核准 | **定稿版达标** |
| **Creative and Critical Thinking (25)** | 版面美观清晰、交互流畅、避开地图、洞察紧扣 NASDAX P-Card 治理与财务实务 | 全文件 `0` 地图；P1–P5 已统一对齐与留白并消除表格截断及横向滚动条，全 8 页视觉风格统一；P7 双页联动支持供应商集中度与月度净额/贷记拆解及控制建议 | **定稿版达标** |

---

## 二、最终提交 Moodle 前仅剩的人工操作清单

1. **确认 `D4` 与 `D5`**：
   - 向老师/Moodle 确认本组真实组号 **`GroupNo`**（例如 `Group5`）、是否只上传 1 个 `.pbix`、以及是否附带 AI 声明（如需导出全组 AI 使用台账，可运行 `python -X utf8 handoff_logs/query_logs.py --sql "SELECT * FROM v_ai_coversheet_ledger;"`）。
   - 记录 8 位成员与 `Member 1`–`Member 8` 真实姓名及最终上传人。
2. **正式命名并做 30 秒真人手点复核（`U11` / `U12`）**：
   - 将 [GroupNo_dataanalytics_Polished_Candidate.pbix](Polished_Candidate/GroupNo_dataanalytics_Polished_Candidate.pbix) 另存/重命名为 **`GroupNo_dataanalytics.pbix`**（用真实组号替换 `GroupNo`）。
   - 在 Windows Power BI Desktop 中打开，确认默认落在 `Problem 1`、顺手人工 `Ctrl+Click` 一次 `Spending drivers →` / `← Procurement review` 往返按钮及 `US shares (%)` 中 `IL` 条形后保存关闭（或确保未带意外筛选状态关闭）。
3. **Moodle 上传并下载回开验证（`U12`）**：
   - 在截止时间 **`2026-12-11 15:00`** 前上传 `GroupNo_dataanalytics.pbix` 至 Moodle；
   - **务必从 Moodle 下载刚上传的文件回本地非同步盘再次打开**，确认可正常渲染全部 8 页并保留上传回执截图。
