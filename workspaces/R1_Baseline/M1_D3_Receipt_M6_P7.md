# M1 D3 回执：M6 P7 国家范围与交互

日期：2026-12-03
M1 分支：`role/M1`
结论：**采纳 M6 的两国范围与交互设计；旧 M6 固定源稿本机打开仍受阻；M7 候选本机 D3 核心路径已通过。** 本回执对旧 M6 固定源稿仍为 `PARTIAL`。另见 [M7 候选本机实测回执](M1_M7_Desktop_Receipt.md)，其中截图由 M1 本机采集。

## 固定输入

- M6 固定提交：`c8b2b85647db8580573b1b7789fba8396110f2eb`
- 输入：`workspaces/R6_P7/v1_P7.pbix`
- SHA-256：`493110decf5310d9d5a211ce5bd38e467a43d31ef4dc597c94a371fc0076f468`
- M6 自有回执：该提交的 `workspaces/R6_P7/M1_D3_Receipt.md`；Desktop 版本记录为 Power BI Desktop `2.160.1151.0 x64`。

## M1 静态核对及收到的交互证据

M1 取得与上述固定提交相同哈希的本地只读副本，并以 PBIXRay 检查嵌入模型和报表定义：原始 49,008×11 个业务数据单元格与 M1 基线一致；M6 新增一个隐藏类别标签列，故模型表共 12 列。原有三个 `Scatter*` 度量值仍在，且新增的 P7 度量值存在。EMPID、交易号、ZIP 保持文本/不汇总，TAX 格式为 `0.00`。模型文件可由解析器读取；这些静态结果不能代替 Desktop 交互验收。

以下交互数值来自 M6 在其固定文件上的 Power BI Desktop 实测和截图。M1 已检查回执与原截图内容，并将必要截图按原字节放在本目录，文件名前缀 `M6_` 表示截图由 M6 提供；M1 没有在本机重现这些点击路径。

| 路径 | M6 截图读数 | M1 判读 |
| --- | --- | --- |
| P7 采购首页默认全公司、全日期 | 49,008 笔、$6,876,303.63；美国固定地理分母 47,791 笔、$6,626,319.15 | 与两国口径一致；通过回执证据采纳 |
| 首页国家选择 INT（全期） | 1,217 笔、$249,984.48 | 与 M1/M2 固定基线国家汇总相符；M6 的交互范围读数由 M6 截图和回执提供，M1 未本机重放 |
| 首页选择 INT、日期设为 2018 年 4 月 | 21 笔、$4,188.69；前五占 83.36% | 符合 M2 独立对账的 INT 总额和 M6 页内口径 |
| 选择 AIRLINES 类别 | 交易 30675 与 31742，合计 $1,025.81 | 与类别明细相符 |
| 转到第二页比较全公司四月和六月，再返回 | 四月 $407,623.65；六月 $260,943.34；净变动 -$146,680.31；返回后仍显示 INT/四月与 83.36% | 接受为公司比较页；保留首页筛选的返回行为有 M6 截图佐证 |
| 清除首页国家和日期筛选 | 全公司前五占比 10.39% | 符合默认口径 |

对应的 M6 原截图：

- [首页全公司](Evidence/M6_38_Procurement_Review.jpg)
- [INT 四月明细](Evidence/M6_42_April_INT.jpg)
- [航空交易追溯](Evidence/M6_43_Airline_Category_Trace.jpg)
- [四月/六月比较](Evidence/M6_44_Spending_Drivers.jpg)
- [返回后保留 INT/四月](Evidence/M6_46_Return_April_INT.jpg)
- [清除筛选](Evidence/M6_47_Reset.jpg)
- [M6 完整截图目录及哈希来源](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/tree/c8b2b85647db8580573b1b7789fba8396110f2eb/workspaces/R6_P7/Evidence)

## 国家范围决定

**采纳 M6 方案。** 主 P7 页以全公司两国为默认采购范围；按国家切片器可检查 USA 或 INT。州图和城市表单独固定 USA 全期分母，并在标题中说明；第二页用于两国 2018 年 4 月至 6 月支出变动比较。M6 报告原备用页上的 `COUNTRY=USA` 页面筛选和旧钻取入口已从 M6 成品副本移除，避免将美国数据误标为全公司。M6 的页面设置和上述截图支持此结论。

## M1 本机 Desktop 尝试及限制

M1 在本机 Power BI Desktop `2.160.1151.0`（64 位，2026 November）中打开 M1 基线成功，但对上述固定哈希的 M6 副本重试仍被拒绝。通过弹窗“复制详细信息”取得的文本包含：`Feedback Type: Frown (Error)`、`Product Version: 2.160.1151.0 (26.11)+fa98583fc25e3043c51ca825580d994cef5089a2 (x64)`、`PowerBINonFatalError_ErrorCode: MashupValidationError`；用户可见错误仍为“此文件已损坏，或是使用无法识别的 Power BI Desktop 版本创建的，无法打开”。其余调用栈为通用 Mashup host 栈，没有指出具体查询、M 表达式或内层异常。M6 回执也记录相同的 `2.160.1151.0 x64` 版本。因此，现有证据不能将原因归结为版本不兼容或文件损坏，Mashup 校验/加载问题的具体根因仍未确定。失败画面保存在 [Evidence/14_M6_PBIX_OpenFailure_20261203.png](Evidence/14_M6_PBIX_OpenFailure_20261203.png)。未刷新数据源，未编辑或保存 M6 文件，也未对弹窗作 PASS 判断。

据此，**D3 的范围设计与 M6 提交的 Desktop 结果予以采纳；旧 M6 源稿本机交互复测仍为 PARTIAL/待测**。请在可打开该固定文件的 Power BI Desktop 上重放国家、日期、类别、跨页及返回路径。M7 候选模型抽检已完成，M8 独立跨机验收待做。此回执不是 M8 独立验收，也不是全组 UAT 完成声明。

## M7 八页终版候选的 M1 模型抽检

- 固定来源：`origin/role/M7` 提交 `ee32e6acda8305007d503813802e07a040e59766`；候选 `workspaces/R7_Integration/GroupNo_dataanalytics_Candidate.pbix`；SHA-256 `a63a81c4b2da17bb882c3fee14e975390bea5ecbff17705aad35767dc9968eab`。与 M7 的 [全量集成回执](https://github.com/ccbin0910-rgb/BUSI2111-AIS_CW_3/blob/ee32e6acda8305007d503813802e07a040e59766/workspaces/R7_Integration/M7_Full_Integration_Receipt.md) 中记录的候选哈希相符。
- 方法：将该固定提交中的 PBIX 只读提取至本机临时审查目录，用 PBIXRay 0.15.5 读取 TRANSACTIONS 数据和模型元数据；逐行逐列对照 M1 固定基线 `v0_Baseline_Inspected.pbix`。
- 结果：49,008 行；11 个原始业务字段的值与类型均与 M1 基线完全相同。候选表实际为 12 列，额外一列 `P7 category label` 为隐藏列。交易号 49,008 个且唯一；EMPID、`TRANSACTION NUMBER (T#)`、ZIP 的 `SummarizeBy=2`（不汇总）；TAX 的格式字符串为 `0.00`。三个原有公式与 M1 基线逐字相同：`ScatterAverageAmount = AVERAGE(TRANSACTIONS[AMOUNT])`、`ScatterNumberTransactions = count(TRANSACTIONS[TRANSACTION NUMBER (T#)])`、`Scattersumamount = sum(TRANSACTIONS[AMOUNT])`。机器可读核验结果见 [M7_Candidate_Model_Spotcheck.json](M7_Candidate_Model_Spotcheck.json)。
- 范围：这是 M1 对固定候选的**静态底层模型抽检**，不是 M1 在 Power BI Desktop 中重放 M6 的国家/日期/类别/双向导航交互，也不是 M8 跨机验收。M7 回执所列 Desktop 交互截图是 M7 证据，不代表 M1 亲自执行。以上记录描述此前的静态抽检范围；随后已完成 M7 候选本机 D3 核心交互，见 [后续实测回执](M1_M7_Desktop_Receipt.md)。旧 M6 源稿仍为 `PARTIAL`；M8 仍为 `NOT_RUN`。
