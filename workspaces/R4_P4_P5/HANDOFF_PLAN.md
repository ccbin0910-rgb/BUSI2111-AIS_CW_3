# M4｜P4–P5 交接计划

发起成员 M4，分支 `role/M4`。本计划对应 [M8 阻塞清单](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/tree/891a9b2/workspaces/R8_UAT)。P4 与 P5 已通过 M4 本机 Power BI Desktop 实测。M2 独立复核、M7 集成与 M8 跨机验收均待回执。

## 固定输入

[报表及证据所在提交](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/commit/88a3136954d0280e1cebde60aec61b5b985acff0)。下表为该提交中原始文件字节的 SHA-256。文本文件如经本地 Git 改写换行，可使用 GitHub 的原始文件核对。

| 文件 | SHA-256 |
| --- | --- |
| [v1_P4_P5.pbix](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/88a3136954d0280e1cebde60aec61b5b985acff0/workspaces/R4_P4_P5/v1_P4_P5.pbix) | `5656da3b2360547455f019379b19edd21ea4f0d071b231e7840700b6041d2a44` |
| [P4_P5_Measures.dax](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/88a3136954d0280e1cebde60aec61b5b985acff0/workspaces/R4_P4_P5/P4_P5_Measures.dax) | `9d190667e70bde0790eba40d4609efb7036513a64117e6fd2b95cad98f2a648d` |
| [P4_Employees_Desktop.csv](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/88a3136954d0280e1cebde60aec61b5b985acff0/workspaces/R4_P4_P5/P4_Employees_Desktop.csv) | `35d2d3f84c6b1e600b59bd39d268555fc2f85fe4abcfd00a2187b6cc8b8a8f50` |
| [P4_Detail_Desktop.csv](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/88a3136954d0280e1cebde60aec61b5b985acff0/workspaces/R4_P4_P5/P4_Detail_Desktop.csv) | `dbb25bb410f0a781bb26b6014a966fd7b18d209326e4f1eadb1e80906dd1668c` |
| [P5_OverLimit_Desktop.csv](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/88a3136954d0280e1cebde60aec61b5b985acff0/workspaces/R4_P4_P5/P5_OverLimit_Desktop.csv) | `3afcc7c12d09b90e430e5e7b720e209eb8776afb11ce5d6883dbc27825767bf6` |
| [P4_Desktop.png](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/88a3136954d0280e1cebde60aec61b5b985acff0/workspaces/R4_P4_P5/P4_Desktop.png) | `5891755803baf17030a78549152953b3acfcfc687fe15895897e77cf5bab52d5` |
| [P4_EMP198_Desktop.png](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/88a3136954d0280e1cebde60aec61b5b985acff0/workspaces/R4_P4_P5/P4_EMP198_Desktop.png) | `232f22960ea885ae11f7bc3d7ebc236d6c12699498b0d2d6e61b2f2b57365880` |
| [P5_Desktop.png](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/88a3136954d0280e1cebde60aec61b5b985acff0/workspaces/R4_P4_P5/P5_Desktop.png) | `f126968f3ae75fb7d05cd9e940089300d6a97cc948e8880b7696898d8bb15287` |

## M2｜独立复核

1. 使用 [M2 对账工作簿及口径](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/tree/f525e81/workspaces/R2_Reconciliation) 和 M1 逐笔数据独立核对三份 Desktop CSV。核对 P4 的员工笔数及 29 笔退款的交易号、商户、日期、金额，核对 P5 的 10 名超限员工、净额、超额和排序，金额比对到分。
2. 核对随附 DAX 与 PBIX 内嵌度量值及视觉配置。P4 仅计 `AIRLINES` 且税前 `AMOUNT < 0`，员工至少 3 笔。P5 以入账日 `2017-07-01 ≤ DATE < 2018-07-01` 计算税前净支出，超过 $50,000 的部分为 `OVERSPENT`。
3. 在 `role/M2`、`workspaces/R2_Reconciliation/M4_P4_P5_Review_Receipt.md` 记录输入提交与哈希、核对结果、差异和未测项，将固定回执链接交给 M4 和 M7。Power BI Desktop 的交互复测归 M7、M8。

## M7｜集成并交 M8 验收

1. 核对上述 PBIX 和 DAX 哈希。在现有集成候选的独立副本上迁移 P4/P5 视觉和四个度量值，检查字段绑定、重名度量、财年及视觉筛选。等待 M2 回执时可以准备迁移和本机测试，锁定候选版本前核对回执。
2. 在 Power BI Desktop 确认 P4 左表为员工 348、362、198，对应 20、6、3 笔。左表对明细表使用 `Filter` 交互。点击 198 应仅见 9124、33878、33879，清除选择应恢复全部 29 笔明细。
3. 确认 P5 只显示 10 名超限员工，`OVERSPENT` 降序。首行员工 190 的财年净支出为 $190,484.79，超额 $140,484.79。导出或抽查页面金额，与 M2 回执核对。
4. 在 `role/M7` 的 `workspaces/R7_Integration/` 保存集成回执、候选文件 SHA-256 和两页截图或导出证据。将固定链接交 M4 和 M8，供 M8 跨机执行 U05、U06。

交接安排沿用全组集成与验收节奏，M2 回执用于集成锁版，M7 候选用于 M8 终验。M4 收到回执后按采纳、需补测或待决定登记结案。

日志见 [M4 交接记录](../../handoff_logs/entries/20261203_1319_M4_handoff_plan.sql)。
