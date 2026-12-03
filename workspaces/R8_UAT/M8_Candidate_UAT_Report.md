# M8 跨机实测验收报告｜M7 八页候选稿（采纳 M1 `522331b` 与 M2 `387f582` 后更新）

- **验收角色与分支**：M8 / `role/M8`
- **验收设备与软件**：**不同于 M7 集成机的另一台 Windows 电脑**；Power BI Desktop **`2.160.1151.0`**（`26.11`），本地非同步盘工作目录。
- **被测候选文件**：[M7 `ee32e6a`](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/commit/ee32e6a6a5eb8414fb6a520280279eb7c702d739) 交付的 `workspaces/R7_Integration/GroupNo_dataanalytics_Candidate.pbix`，实测 SHA-256 **`a63a81c4b2da17bb882c3fee14e975390bea5ecbff17705aad35767dc9968eab`**。
- **已采纳的上游最新闭环**：
  1. [M1 `522331b`](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/commit/522331b99b05e12d9a75931612c7c4b0ff04c620)：完成候选底层模型抽检（`49,008 × 11` 原值/类型、`EMPID/T#/ZIP` 不汇总、`TAX 0.00`、3 个 `Scatter*` 原样保留）与本机 D3 往返实测（`PASS`）。
  2. [M2 `387f582`](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/commit/387f5824df0d0667465604d7ef58a753ef4b30f2)：完成 M4（P4–P5）、M5（P6 70 类与 245 词英文）与 M6（P7 `10.39%`/`20.61%`/`83.36%`/`94.35%`/`59.34%`/`-$146,680.31`/`-$13,067.12` 与 333 词两页英文）的全部独立复算与英文审定，无数据或文稿阻断项。
- **本轮总结论**：**`PARTIAL`（技术开发、全组互审、独立复算与跨机桌面 `U01`/`U03`/`U05`–`U11` 均已 `PASS`，`U04` 为 `PARTIAL`；全组仅余 `U02` 中的 `D4`/`D5` 正式确认，以及 `U12` 按真实组号另存为 `GroupNo_dataanalytics.pbix` 后上传 Moodle）**。

---

## 一、`U01`–`U12` 逐项实测与采纳台账

| 用例 | 状态 | 实测过程、上游采纳与证据 |
| --- | --- | --- |
| `U01` | **PASS**（候选版） | 跨机表格视图 `表: TRANSACTIONS (49,008 行)`、`TAX 0.00`；模型视图仅 `AMOUNT`/`TAX` 带 `Σ`，保留 `P7 category label` 隐藏列；同步采纳 M1 `522331b` 模型抽检。证据：[Full_UAT_TableView.png](Evidence/Full_UAT_TableView.png)、[Full_UAT_ModelView.png](Evidence/Full_UAT_ModelView.png) |
| `U02` | **NOT_RUN**（待人工确认） | `D1`–`D3` 与全组 M1–M7 互审已全部闭环；**仅余 `D4`（正式 `GroupNo` 与 Moodle 提交细则）及 `D5`（8 人真实姓名绑定）尚待组长确认登记**。 |
| `U03` | **PASS**（候选版） | 默认打开页 `Problem 1`，4 张卡片显示 `49008`、`6,876,303.63`、`140.31`、`464`，无缩写无截断。证据：[Full_UAT_P1.png](Evidence/Full_UAT_P1.png) |
| `U04` | **PARTIAL** | 实机截图确认 P2 首行 `HOTELS/MOTELS/INNS/RESORT 651,478.39` / 总计 `6,876,303.63`，P3 首行 `EATING PLACES, RESTAURANTS 5268` / 总计 `49008 / 6,876,303.63 / 140.31`；[reconcile_full_uat.py](reconcile_full_uat.py) 比对 M2 工作簿：P3 220/220 类 0 偏差且降序、P2 前 26 行 + 总计 0 偏差且降序；Win32 `Save As` 对话框受 UIPI 隔离，终版手工提交前顺手点一次 P2 `Export data` 即可补齐独立 CSV。证据：[Full_UAT_P2.png](Evidence/Full_UAT_P2.png)、[Full_UAT_P3.png](Evidence/Full_UAT_P3.png)、[Full_UAT_Data_Reconciliation.json](Evidence/Full_UAT_Data_Reconciliation.json) |
| `U05` | **PASS**（候选版） | 左表 `348(20)`/`362(6)`/`198(3)`；实机点击 `198` 右表精准 Filter 出 `33878`、`33879`、`9124`；同步采纳 M2 `387f582` 29 笔逐行对账。证据：[Full_UAT_P4_All.png](Evidence/Full_UAT_P4_All.png)、[Full_UAT_P4_EMP198.png](Evidence/Full_UAT_P4_EMP198.png) |
| `U06` | **PASS**（候选版） | 实机抓取 10 名超限员工 `190`..`141` 排序与金额（总支出 `757,000.38`）同 M2 `387f582` 零偏差。证据：[Full_UAT_P5.png](Evidence/Full_UAT_P5.png)、[Full_UAT_P5_Live.csv](Evidence/Full_UAT_P5_Live.csv) |
| `U07` | **PASS**（候选版） | 70 气泡散点图与 `ScatterNumberTransactions >= 100` 保留；436px 展宽文本框在 12pt 下于跨机一屏完整可读；同步采纳 M2 `387f582` 70 类与 245 词审定。证据：[Full_UAT_P6.png](Evidence/Full_UAT_P6.png) |
| `U08` | **PASS**（候选版） | 全局及全 8 页 `page_filters = 0`（无残留 `USA` 陷阱）；D1 `10.39%`，点 `INT` 更新为 `20.61%`/`$249,984.48`/`EURAIL`，点 `AIRLINES` 追查至 `$543,854.69`（`15923 $13,000`），进入 D2 保持全公司 `-$146,680.31`；D1/D2 双向按钮 `Ctrl+Enter` 往返及 `INT 四月 83.36%` 保留并采纳 M1 `522331b` 实测。证据：[Full_UAT_P7_D1_Default.png](Evidence/Full_UAT_P7_D1_Default.png)、[Full_UAT_P7_D1_INT.png](Evidence/Full_UAT_P7_D1_INT.png)、[Full_UAT_P7_D1_Airlines.png](Evidence/Full_UAT_P7_D1_Airlines.png)、[Full_UAT_P7_D2.png](Evidence/Full_UAT_P7_D2.png) |
| `U09` | **PASS**（候选版） | 全文件扫描 8 页所有视觉对象：`0` 地图、`0` 占位符。证据：[Full_UAT_Static_Verification.json](Evidence/Full_UAT_Static_Verification.json) |
| `U10` | **PASS**（候选版） | P6 `245 words`（≤600）、P7 D1 `162` + D2 `171` = `333 words`（≤600）；文中全部数字与逻辑已由 M2 `387f582` 独立逐笔复算核准，且与 M8 跨机实测画面完全吻合。 |
| `U11` | **PASS**（候选版） | 在不同于 M7 的 Windows 电脑 `2.160.1151.0` 本地非同步目录打开全部 8 页实测无断链报错；最终按正式组号重命名为 `GroupNo_dataanalytics.pbix` 后做一次快速复开即可。 |
| `U12` | **NOT_RUN**（待人工交件） | 需由团队确认 `D4` 正式 `GroupNo` 后将候选另存为 `GroupNo_dataanalytics.pbix`、上传 Moodle 并下载回开验证（截止时间 `2026-12-11 15:00`）。见 [M8_4x25_Rubric_and_Final_Signoff.md](M8_4x25_Rubric_and_Final_Signoff.md)。 |
