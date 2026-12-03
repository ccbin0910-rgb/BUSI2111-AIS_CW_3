# M8 4×25 评分预审与 Moodle 终审交件指南（`U12`）

- **依据文件**：`Assignment_3/Grading Rubrics Assignment 3 - MS POWER BI.pdf` p.1、`Lab/Session 3 - Lab slides [BUSI2111].pdf` Slide 17。
- **技术底座**：`origin/role/M7` @ `ee32e6a` 的 `GroupNo_dataanalytics_Candidate.pbix`（SHA-256 `a63a81c4b2da17bb882c3fee14e975390bea5ecbff17705aad35767dc9968eab`），已获 M1（`522331b`）、M2（`387f582`）、M5/M6 与 M8 跨机验证。

---

## 一、`4×25` 评分维度预审对照（候选版全部达标）

| 评分维度（满分 25） | 最高档要求要点 | 候选版当前满足证据 | 终审状态 |
| --- | --- | --- | --- |
| **Completeness (25)** | 覆盖 Problem 1–7 全部卡片、表格、散点图与自主仪表板，无空白模板页 | 8 个页面全部完整填充（P1 4 卡、P2–P5 5 表、P6 散点+分析、P7 双页自主仪表板），`0` 个模板占位符 | **候选版达标** |
| **Functionality and Reliability (25)** | 7 题全部准确、排序正确、P4 Filter 联动与 P7 切片器/导航可靠、跨机打开无报错 | P1/P4 精确命中指南基准；P2/P3/P5 与 M2 零偏差；P4 点击 `198` Filter 出 3 笔；P7 `INT`/日期/类别追查及往返导航实测有效；跨机 `2.160.1151.0` 打开无报错 | **候选版达标** |
| **Data analysis (25)** | P6 散点图至少 2 条有价值洞察、P7 自主仪表板至少 2 条有价值发现，均有数据支撑且各自 `<= 600 words` | P6 `245 words`（2 条量化发现：频率 vs 总额、高笔均小总额）；P7 两页合计 `333 words`（商户集中度 `10.39%/20.61%/83.36%`、Illinois 抽样 `51.84%/38.24%`、4–6 月净降 `-$146,680.31` 双分母与航空贷记 `-$13,067.12`）；全数获 M2 `387f582` 复算核准 | **候选版达标** |
| **Creative and Critical Thinking (25)** | 版面美观清晰、交互流畅、避开地图、洞察紧扣 NASDAX P-Card 治理与财务实务 | 全文件 `0` 地图；P6 扩宽 436px 一屏无滚动可读；P7 用双页分别支持供应商集中度侦测与月度净额/贷记拆解，明确区分“账面降幅/贷记冲销”与“真实采购节约”，提出先核原票/审批再定论的控制建议 | **候选版达标** |

---

## 二、最终提交 Moodle 前仅剩的人工 3 步（`D4` / `D5` / `U12`）

1. **确认 `D4` 与 `D5`**：
   - 向老师/Moodle 确认本组真实组号 **`GroupNo`**（例如 `Group5`）、是否只上传 1 个 `.pbix`、以及是否附带 AI 声明（如须声明，可运行 `python -X utf8 handoff_logs/query_logs.py --sql "SELECT * FROM v_ai_coversheet_ledger;"` 导出全组 AI 使用台账）。
   - 记录 8 位成员与 `Member 1`–`Member 8` 真实姓名及最终上传人。
2. **正式命名并快速复开（`U11` / `U12`）**：
   - 将已验证的 `GroupNo_dataanalytics_Candidate.pbix`（SHA-256 `a63a81c4b2da17bb882c3fee14e975390bea5ecbff17705aad35767dc9968eab`）另存/重命名为 **`GroupNo_dataanalytics.pbix`**（用真实组号替换 `GroupNo`），在另一台 Windows 打开确认默认落在 `Problem 1`、全 8 页加载正常（如方便可顺手在 P2 点一次 `Export data` 留存独立 CSV）。
3. **Moodle 上传并下载回开验证（`U12`）**：
   - 在截止时间 **`2026-12-11 15:00`** 前上传 `GroupNo_dataanalytics.pbix` 至 Moodle；
   - **务必从 Moodle 下载刚上传的文件回本地非同步盘再次打开**，确认可正常渲染全部 8 页并保留上传回执截图。
