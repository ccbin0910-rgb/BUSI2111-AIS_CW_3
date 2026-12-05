# M8 跨机实测验收报告｜美化定稿候选版（含 P2/P3 220 类全量对账与 P7 补充复测）

- **验收角色与分支**：M8 / `role/M8`
- **验收设备与软件**：**不同于 M7 集成机的另一台 Windows 电脑**；Power BI Desktop **`2.160.1151.0`**（`26.11`），本地非同步盘工作目录。
- **技术底座与定稿版本**：
  - 上游 M7 交付基线：[M7 `ee32e6a`](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/commit/ee32e6a6a5eb8414fb6a520280279eb7c702d739) `GroupNo_dataanalytics_Candidate.pbix`（SHA-256 `a63a81c4b2da17bb882c3fee14e975390bea5ecbff17705aad35767dc9968eab`）。
  - 本轮经交叉复核报告优化后的**M8 美化定稿候选版**：[workspaces/R8_UAT/Polished_Candidate/GroupNo_dataanalytics_Polished_Candidate.pbix](Polished_Candidate/GroupNo_dataanalytics_Polished_Candidate.pbix)（`1,578,299` 字节，SHA-256 **`40b53f9f33bb2cfacfcf4c5cf9e2c4213e20f6178a04cdd6c97dc4bacf057c9e`**）。
  - 模型与核心逻辑逐字节隔离证明：`DataModel` SHA-256 **`5028e97884e666e018143851f148b8422f19079e2171c192dd9cb2fd24c7b5f4`** 与 `ee32e6a` **100% 相同**；P4、P5 DAX/筛选器及 P6、P7 全部 PBIR JSON 均**逐字节未动**，仅对 P1–P5 页面视觉布局、页头与表格列宽进行了视觉统一优化（[polish_p1_to_p5_layout.py](polish_p1_to_p5_layout.py)）。
- **已采纳的上游最新闭环**：
  1. [M1 `522331b`](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/commit/522331b99b05e12d9a75931612c7c4b0ff04c620)：完成候选底层模型抽检（`49,008 × 11` 原值/类型、`EMPID/T#/ZIP` 不汇总、`TAX 0.00`、3 个 `Scatter*` 原样保留）与本机 D3 往返实测（`PASS`）。
  2. [M2 `387f582`](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/commit/387f5824df0d0667465604d7ef58a753ef4b30f2)：完成 M4（P4–P5）、M5（P6 70 类与 245 词英文）与 M6（P7 `10.39%`/`20.61%`/`83.36%`/`94.35%`/`59.34%`/`-$146,680.31`/`-$13,067.12` 与 333 词两页英文）的全部独立复算与英文审定，无数据或文稿阻断项。
- **本轮总结论**：**`PARTIAL`（技术开发、全组互审、P1–P5 布局美化、跨机 8 页全回归 `U01`/`U03`–`U11` 均已 `PASS` 含 P2/P3 全量 220 类 0 差异对账；全组仅余 `U02` 中的 `D4`/`D5` 正式确认、2 项受沙箱 UIPI 限制的真人鼠标复点 `IL`/`Ctrl+Click` 往返，以及 `U12` 按真实组号另存上传 Moodle）**。

---

## 一、`U01`–`U12` 逐项实测与采纳台账

| 用例 | 状态 | 实测过程、上游采纳与证据 |
| --- | --- | --- |
| `U01` | **PASS**（候选/美化定稿） | `DataModel` SHA-256 与 M7 候选逐字节一致；跨机桌面实测 `49,008` 行、`TAX 0.00`、`EMPID/T#/ZIP` 不汇总、保留 `P7 category label`；同步采纳 M1 `522331b` 模型抽检。证据：[Full_UAT_TableView.png](Evidence/Full_UAT_TableView.png)、[Full_UAT_ModelView.png](Evidence/Full_UAT_ModelView.png)、[Polished_UAT_Static_Verification.json](Evidence/Polished_UAT_Static_Verification.json) |
| `U02` | **NOT_RUN**（待人工确认） | `D1`–`D3` 与全组 M1–M7 互审已全部闭环；**仅余 `D4`（正式 `GroupNo` 与 Moodle 提交细则）及 `D5`（8 人真实姓名绑定）尚待组长确认登记**。 |
| `U03` | **PASS**（美化定稿） | 默认打开页 `Problem 1`；新增统一页头与对称 2×2 卡片网格，4 张卡片显示 `49008`、`6,876,303.63`、`140.31`、`464`，无缩写无截断。证据：[After_UAT_P1.png](Evidence/After_UAT_P1.png) |
| `U04` | **PASS**（美化定稿） | 全幅 1232px 表格重构并消除右侧大留白；从美化定稿版 Power BI Desktop 实机逐行滚动采集 P2（220 类 + 总计）与 P3（220 类 + 总计），经 [reconcile_polished_uat.py](reconcile_polished_uat.py) 比对 M2 基准工作簿：**P2 220/220 类 + `6,876,303.63` 0 缺失 0 差异、P3 220/220 类 + `49008 / 6,876,303.63 / 140.31` 0 缺失 0 差异**。证据：[After_UAT_P2.png](Evidence/After_UAT_P2.png)、[After_UAT_P2_Full.csv](Evidence/After_UAT_P2_Full.csv)、[After_UAT_P3.png](Evidence/After_UAT_P3.png)、[After_UAT_P3_Full.csv](Evidence/After_UAT_P3_Full.csv)、[Polished_UAT_Data_Reconciliation.json](Evidence/Polished_UAT_Data_Reconciliation.json) |
| `U05` | **PASS**（美化定稿） | 左右双表统一等高（`622px`）且消除 `TRANSACTION NUMBER (T#)` 省略号与横向滚动条；保留原计算与筛选逻辑，左表 `348(20)`/`362(6)`/`198(3)`，实机点击 `198` 右表精准 Filter 出 `33878`、`33879`、`9124`；采纳 M2 `387f582` 29 笔逐行对账。证据：[After_UAT_P4_All.png](Evidence/After_UAT_P4_All.png)、[After_UAT_P4_EMP198.png](Evidence/After_UAT_P4_EMP198.png) |
| `U06` | **PASS**（美化定稿） | 居中 `900×490` 表格无裁切无滚动条；实机抓取 10 名超限员工 `190`..`141` 排序与金额（总支出 `757,000.38`）同 M2 `387f582` 零偏差。证据：[After_UAT_P5.png](Evidence/After_UAT_P5.png)、[After_UAT_P5.csv](Evidence/After_UAT_P5.csv) |
| `U07` | **PASS**（逐字节回归） | P6 定义与 `ee32e6a` 逐字节一致；实机回归确认 70 气泡散点图与 245 词分析一屏完整可读；采纳 M2 `387f582` 审定。证据：[After_UAT_P6.png](Evidence/After_UAT_P6.png) |
| `U08` | **PASS**（核心全测；2 项鼠标点击受 UIPI 限制作人工补点说明） | P7 定义与 `ee32e6a` 逐字节一致；`page_filters = 0`；实机验证 D1 默认（`10.39%`/`$714,241.14`/`$6,876,303.63`/`15923`）、`INT`（`20.61%`/`$51,531.62`/`$249,984.48`/`EURAIL`）、**`INT` + `2018/4/1–2018/4/30` 切片（`83.36%`/`$3,491.53`/`$4,188.69`/`21` 笔）**、D2 默认（`-$146,680.31`/`-35.98%`/`94.35%`）及 **D2 选中 `AIRLINES`（4 月 `$97,415.42`、6 月借记 `$9,526.13` + 2 笔退票 `-$13,067.12` = 净额 `-$3,540.99`）**。注：D1 `IL` 柱点击与编辑态 `Ctrl+Click` 往返按钮因沙箱 Windows UIPI 屏蔽模拟按键未自动触发（PBIR `visualLink` 已静态核实有效，M1 `522331b` 本机已实测 D3 往返），交付前由真人鼠标复点 30 秒即可。证据：[After_UAT_P7_D1_Default.png](Evidence/After_UAT_P7_D1_Default.png)、[After_UAT_P7_D1_INT.png](Evidence/After_UAT_P7_D1_INT.png)、[After_UAT_P7_D1_INT_April2018.png](Evidence/After_UAT_P7_D1_INT_April2018.png)、[After_UAT_P7_D2.png](Evidence/After_UAT_P7_D2.png)、[After_UAT_P7_D2_Airlines.png](Evidence/After_UAT_P7_D2_Airlines.png) |
| `U09` | **PASS**（美化定稿） | 全文件扫描 8 页所有视觉对象：`0` 地图、`0` 占位符。证据：[Polished_UAT_Static_Verification.json](Evidence/Polished_UAT_Static_Verification.json) |
| `U10` | **PASS**（美化定稿） | P6 `245 words`（≤600）、P7 D1 `162` + D2 `171` = `333 words`（≤600）；P1–P5 仅新增简明范围页头（各 12–20 词）；全部数字获 M2 `387f582` 与 M8 实机核准。 |
| `U11` | **PASS**（美化定稿） | 在不同于 M7 的 Windows 电脑 `2.160.1151.0` 本地非同步目录实机打开全部 8 页无断链报错；按正式组号重命名为 `GroupNo_dataanalytics.pbix` 后做一次快速复开即可。 |
| `U12` | **NOT_RUN**（待人工交件） | 需由团队确认 `D4` 正式 `GroupNo` 后将 [GroupNo_dataanalytics_Polished_Candidate.pbix](Polished_Candidate/GroupNo_dataanalytics_Polished_Candidate.pbix) 另存为 `GroupNo_dataanalytics.pbix`、上传 Moodle 并下载回开验证（截止时间 `2026-12-11 15:00`）。见 [M8_4x25_Rubric_and_Final_Signoff.md](M8_4x25_Rubric_and_Final_Signoff.md) 与 [M8_PostUAT_Remaining_Optimizations.md](M8_PostUAT_Remaining_Optimizations.md)。 |
