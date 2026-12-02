# M5 · Problem 6 英文分析终稿

状态：`M5 DRAFT VERIFIED AGAINST DATA`；Power BI Desktop 粘贴与排版待人工执行。
词数：**245 words**（按 `scripts/verify_cw3_repo.py` 的 `count_english_words` 口径；上限 600）。
来源：M2 草稿中的三类数字已由 M5 从 M1 `TRANSACTIONS_full.csv` 与 `07_Scatter_Expected.csv` 独立复算；本稿仅重构为明确的“两条洞察”，未改动任何数字。

## 粘贴用正文

```text
The scatter chart plots average pre-tax transaction amount against transaction count for the 70 merchant categories with at least 100 transactions; bubble colour scales with total spend from yellow (low) to red (high). Two patterns are useful for P-Card oversight.

Insight 1 — frequency does not imply value. Eating places and restaurants had the highest transaction count (5,268) but a low average of $81.71, producing $430,473.22 of net spend. Hotels/motels/inns/resorts had fewer than half as many transactions (2,166), yet a much higher average of $300.77 and the largest total spend ($651,478.39). A volume-only review would concentrate on restaurants, while a value-only review would concentrate on lodging. NASDAX should use both dimensions: sample restaurant purchases for documentation and approval checks, and review lodging charges against travel approvals and negotiated rates.

Insight 2 — a high average can hide a small total. Miscellaneous publishing and printing had the highest average among the 70 categories ($450.72) but only 172 transactions, so total spend was just $77,524.34. Ranking by average alone would overstate its budget importance, while ranking by total spend alone would overlook it. NASDAX should treat it as a targeted sample for invoice and approval checks, not as a major spend category.

These two patterns show how the chart supports triage: frequency, average value and total spend answer different questions. The next step is to inspect the underlying invoices, approvals and refunds before drawing conclusions.
```

## 两条洞察的结构

| 洞察 | 观察 | 数字证据 | 管理动作 |
|---|---|---|---|
| Insight 1：高频 ≠ 高价值 | 餐厅笔数最多但笔均低；住宿笔数不到餐厅一半，笔均和总额更高 | 餐厅 5,268 笔 / $81.71 / $430,473.22；住宿 2,166 笔 / $300.77 / $651,478.39 | 餐厅查单据与审批；住宿查差旅审批与协议价 |
| Insight 2：高笔均可能掩盖小总额 | 出版印刷笔均 70 类最高，但笔数少、总额小 | 172 笔 / $450.72 / $77,524.34 | 作为定向抽查对象，不当作主要支出类别 |

## 数字 → 来源对照

| 文中数字 | 精确类别标签 | 来源 | 复算结果 |
|---|---|---|---|
| 70 个类别 ≥100 笔 | — | M1 `07_Scatter_Expected.csv` | 70 行；全量复算同样 70 类 |
| 5,268 / $81.71 / $430,473.22 | `EATING PLACES, RESTAURANTS` | M1 `TRANSACTIONS_full.csv` / `07_Scatter_Expected.csv` | 笔数最多；总额与笔均逐项一致 |
| 2,166 / $300.77 / $651,478.39 | `HOTELS/MOTELS/INNS/RESORT` | 同上 | 总额最高；笔数少于餐厅一半 |
| 172 / $450.72 / $77,524.34 | `MISCELLANEOUS PUBLISHING AND PRINTING` | 同上 | 70 类中笔均最高 |
| 颜色黄→红 = 总额低→高 | `Scattersumamount` | v0 `Report/definition/.../visual.json` | 渐变 `#fae99f` → `#be4a47` |
| 至少 100 笔门槛 | `ScatterNumberTransactions` | v0 P6 视觉筛选 | `ComparisonKind 2`，`100L` |

## 口径说明

- 金额为税前 `AMOUNT` 的净额，含退款/负值；笔均为净额除以交易笔数。
- 散点图覆盖完整数据期（2017-03-01 至 2018-11-30），不限于 FY17-18。
- 文中只把退款/异常表述为“待核对”，没有认定为舞弊或错误。
- 两条 Insight 标题在文本框中建议加粗；加粗不影响词数。

## 给 M2 的复核点

1. 逐项核对上表四组数字与你的 `Reconciliation_Workbook.xlsx` / 复算脚本是否零差异。
2. 确认“两条洞察”的结构与措辞符合你对 P6 的定稿要求；如只做措辞微调，请保持数字不变。
3. 确认 245 words ≤ 600，且没有把完整数据期误写成 FY17-18。
