# M8 独立终验台账（U01–U12｜美化定稿候选版更新）

- **工作分支**：`role/M8`
- **当前总状态**：`PARTIAL（美化定稿版技术验收 U01, U03–U11 全部 PASS，含 P2/P3 220 类全量对账与 P7 INT+四月/AIRLINES 补充实测；仅余 D4/D5 确认、2 项真人顺手复点及 U12 正式命名上传 Moodle）`
- **被测最终候选文件**：[workspaces/R8_UAT/Polished_Candidate/GroupNo_dataanalytics_Polished_Candidate.pbix](Polished_Candidate/GroupNo_dataanalytics_Polished_Candidate.pbix)（基于 M7 `ee32e6a` 美化 P1–P5 布局，SHA-256 **`40b53f9f33bb2cfacfcf4c5cf9e2c4213e20f6178a04cdd6c97dc4bacf057c9e`**，`DataModel` 与 P6/P7 逐字节一致）
- **详情与后续清单**：[M8_Candidate_UAT_Report.md](M8_Candidate_UAT_Report.md) · [M8_4x25_Rubric_and_Final_Signoff.md](M8_4x25_Rubric_and_Final_Signoff.md) · [M8_PostUAT_Remaining_Optimizations.md](M8_PostUAT_Remaining_Optimizations.md)

| 用例 ID | 检查维度 | 当前状态 | 已观测证据 / 剩余动作 |
| --- | --- | --- | --- |
| `U01` | 基线与模型完整性 | **PASS**（美化定稿） | `DataModel` SHA-256 与 M7 `ee32e6a` 逐字节相同；跨机桌面实测 `49,008` 行、`TAX 0.00`、`EMPID` 等不汇总、保留 `P7 category label`；采纳 M1 `522331b` 抽检。 |
| `U02` | `D1`–`D5` 闭环核查 | **NOT_RUN**（待确认） | `D1`–`D3` 与全组 M1–M7 互审全部完成；仅余 **`D4`（正式组号与 Moodle 政策）** 与 **`D5`（8 人实名分工）** 待组长确认。 |
| `U03` | Problem 1 基准命中 | **PASS**（美化定稿） | 跨机默认打开 `Problem 1`；对称 2×2 卡片网格 + 页头，4 卡显示 `49008`、`6,876,303.63`、`140.31`、`464`（`After_UAT_P1.png`）。 |
| `U04` | Problem 2 & 3 对账与排序 | **PASS**（美化定稿） | 实机全量采集并经 `reconcile_polished_uat.py` 核对 M2 工作簿：**P2 220/220 类 + `6,876,303.63` 0 缺失 0 差异且降序；P3 220/220 类 + `49008 / 6,876,303.63 / 140.31` 0 缺失 0 差异且降序**。 |
| `U05` | Problem 4 航空退货下钻 | **PASS**（美化定稿） | 左右双表等高无滚动条，左表 `348(20)`/`362(6)`/`198(3)`；点击 `198` 精准 Filter 出 `33878`、`33879`、`9124`；采纳 M2 `387f582` 29 笔复算。 |
| `U06` | Problem 5 财年与 `OVERSPENT` | **PASS**（美化定稿） | 居中 `900×490` 无滚动条；10 名超限员工 `190`..`141` 排序与金额同 M2 `387f582` 零偏差，总额 `757,000.38`。 |
| `U07` | Problem 6 散点图与筛选 | **PASS**（逐字节回归） | 70 气泡散点图与 `>=100` 保留；436px 展宽框 12pt 一屏可读；采纳 M2 `387f582` 70 类与 245 词核准。 |
| `U08` | Problem 7 `COUNTRY` 筛选与交互 | **PASS**（核心全测） | 0 残留页面/全局筛选；`INT` 更新 `20.61%`/`$249,984.48`/`EURAIL`；`INT + 2018/4` 实机验证 `83.36%`/`$4,188.69`/`21` 笔；D2 `-$146,680.31` 及 `AIRLINES` 实机验证 6 月贷记 `-$13,067.12`/净额 `-$3,540.99`。真人交件前可顺手补点 `IL` 柱与 `Ctrl+Click` 往返。 |
| `U09` | 禁用地图全局扫描 | **PASS**（美化定稿） | 全 8 页静态扫描 `0` 地图、`0` 占位符。 |
| `U10` | 文本词数与数字真实性 | **PASS**（美化定稿） | P6 `245 words`、P7 `162+171=333 words`（均 `<=600`）；全部数字与陈述获 M2 `387f582` 逐笔复算核准并与实机画面一致。 |
| `U11` | **跨机 Windows 打开复测** | **PASS**（美化定稿） | 在不同于 M7 的 Windows 电脑 `2.160.1151.0` 打开美化定稿版全部 8 页无断链报错；按 `GroupNo` 改名后快速复开确认即可。 |
| `U12` | `4×25` 评分表与 Moodle 回执 | **NOT_RUN**（待交件） | 4×25 技术预审全达标；待组长定下 `GroupNo` 将美化定稿版另存为 `GroupNo_dataanalytics.pbix`、上传 Moodle 并下载回开签收（截止 `2026-12-11 15:00`）。 |
