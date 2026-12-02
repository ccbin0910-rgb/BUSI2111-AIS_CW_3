# M5 · Problem 6 Power BI Desktop 手动步骤清单

适用文件：`workspaces/R5_P6/v1_P6.pbix`（已由 Agent 从 M1 的 v0 原样复制，SHA-256 `721421d52963c9965e9343a10fd64f5e5cb25d579693ebbbca2409b613c0ec0b`）。
目标：核验 P6 散点图 → 导出并比对 70 类数据 → 粘贴 245 词英文分析 → 保存重开 → 留证据。
原则：**只动 P6 页的文本框（和可选 Tooltip）**；不改数据模型、其他页面、散点图 X/Y/Details/颜色/筛选。

## 0. 开工前

- 在非 OneDrive/iCloud 实时同步目录打开仓库；确认当前分支 `role/M5`，目录 `workspaces/R5_P6/`。
- 使用支持 PBIR 的 Power BI Desktop 版本（v0 由 M1 以 PBIR 保存）。
- 如果 `v1_P6.pbix` 打不开：先核对 Desktop 版本与“增强元数据/PBIR”能力，联系 M1；**不要**静默改用老师原始 PBIX。回退必须经你确认并重新核对度量/筛选。
- 不要刷新数据源；使用文件内缓存。不要改数据模型或 Power Query。

## 1. 打开文件

1. 启动 Power BI Desktop。
2. `File → Open`，选择 `workspaces/R5_P6/v1_P6.pbix`。
3. 左侧页面列表选中 **`Problem 6 Analysis`**（Page 5）。
4. 确认页面能看到左侧散点图、右侧文本框；如果出现“无法加载视觉对象”等错误，先截图记录，不要继续。
人工批注：能看到散点图，但是基本集中在最左侧1000栏以下，非常集中，颜色对比度很小几乎没有区别。后续1000-2000、2000-3000只有两个点。


## 2. 核验散点图（只读，不改）

1. 点击散点图，打开右侧 **Visualizations / 可视化** 窗格。
2. 核对字段井：
   - **X axis / X 轴**：`ScatterNumberTransactions`
   - **Y axis / Y 轴**：`ScatterAverageAmount`
   - **Details / 详细信息**：`CATEGORY`
3. 核对颜色渐变（不改）：
   - 打开 **Format visual / 设置视觉对象格式** → **Visual / 视觉对象** → **Data colors / 数据颜色**（不同版本可能在 `Bubbles`/`Markers` 下）。
   - 找到 `fx`/渐变设置，确认基于 **`Scattersumamount`**，最小值 `#fae99f`，最大值 `#be4a47`。
   - 如果界面只显示颜色但看不到 measure，截图记录实际界面，不必强行修改。
人工批注；没有你说的入口，没有找到颜色，但图中有渐变


4. 核对视觉筛选：
   - 打开 **Filters / 筛选器** 窗格。
   - **Filters on this visual / 此视觉对象上的筛选器**：应有 `ScatterNumberTransactions` **is greater than or equal to / 大于或等于** `100`。
   - **Filters on this page / 此页上的筛选器**：应为空。
   - **Filters on all pages / 所有页面上的筛选器**：应为空。
5. 目视确认散点图显示 **70 个类别气泡**（不必逐个计数；导出后脚本会精确核对 70 行）。
6. 如果发现 X/Y/Details/颜色/筛选被改动或缺失：先不要继续，截图并告知我/M1；不要自行“修复”后当作原样。

## 3. 导出散点数据

1. 选中散点图，点击右上角 **More options / 更多选项（…）**。
2. 选择 **Export data / 导出数据**。
3. 如弹出选择，优先选 **Summarized data / 汇总数据**（一行一个类别）；如果只有底层数据也可，脚本支持明细聚合。
4. 保存到 `workspaces/R5_P6/P6_Scatter_Desktop_Export.csv`。
5. 用 Excel 打开确认：
   - 表头 + **70 行**数据（汇总导出）；
   - 不要编辑、不要另存为 xlsx；保持原 CSV。
人工批注：核验成立，共71行（含表头），正确

## 4. 用脚本比对（期望零差异）

在仓库根目录打开 Git Bash，执行：

```bash
python -X utf8 workspaces/R5_P6/compare_p6_export.py "workspaces/R5_P6/P6_Scatter_Desktop_Export.csv"
```

期望最后一行：`RESULT: PASS - Desktop export matches the expected 70-category table.`

脚本会处理：改列名、加无关列、打乱顺序、Total 行、`$`/千分位、UTF-8 BOM/UTF-16、逗号/制表符、汇总或明细导出。

如果 `RESULT: FAIL`：
- 把完整输出和 `P6_Scatter_Desktop_Export.csv` 发给我/M2；
- 先不要粘贴文案或声称通过；
- 常见原因：只导出了部分类别、筛选被改、导出的是未汇总的原始字段、类别名被截断。

## 5. 截图留证

保存到 `workspaces/R5_P6/`，建议文件名：

| 文件名 | 内容 |
|---|---|
| `P6_Scatter_Desktop.png` | 完整散点图（能看到气泡与坐标轴） |
| `P6_Filter_Proof.png` | Filters 窗格，显示 `ScatterNumberTransactions >= 100`，页面/报表筛选为空 |
| `P6_Textbox.png` | 粘贴后的右侧文本框（全文可见） |
| `P6_Reopened.png` | 保存、关闭、重开后的 P6 页面 |
| `P6_Tooltip_*.png`（可选） | 三个重点类别的 Tooltip 截图 |

截图要能看清页面标题、筛选条件和数字；不要裁掉关键 UI。

## 6. 可选：Tooltip（不改图口径）

1. 选中散点图 → Visualizations → **Tooltips / 工具提示**。
2. 可加入 `Scattersumamount`（建议）以及 `ScatterNumberTransactions`、`ScatterAverageAmount`。
3. 鼠标悬停三个重点类别，确认 Tooltip 显示总额/笔数/笔均。
4. **不要**改 X/Y/Details/颜色/`>=100` 筛选；如果误改，立即 Ctrl+Z。
5. 如果加入后排版或性能异常，删除新增 Tooltip 字段，保留原图。

## 7. 粘贴英文分析

1. 点击右侧文本框 → **Edit / 编辑**。
2. 选中并删除占位文字 `Type your analysis here:`。
3. 从 [P6_Analysis_Text_EN.md](P6_Analysis_Text_EN.md) 的代码块复制**全文**（245 words），粘贴。
4. 建议把 `Insight 1 — ...`、`Insight 2 — ...` 两行加粗；不要改数字、类别名或词句顺序。
5. 字体 Arial 10–12pt，行距 1.0–1.1；确保：
   - 全文在一屏内可见，**无滚动条**；
   - 不与左侧散点图重叠；
   - 不超出页面右边界。
6. 如果 12pt 放不下，降到 11pt 或 10pt；**不要通过删数字/删洞察来缩短**。上限 600 词，当前 245 词。
7. 不需要额外加大标题；页面标签已经是 `Problem 6 Analysis`。

## 8. 保存与重开

1. `File → Save`（Ctrl+S），保存到原路径 `workspaces/R5_P6/v1_P6.pbix`。
2. 如果弹出格式提示，保持 `.pbix`；不要另存为新文件名。
3. 关闭文件，再重新打开同一文件。
4. 重开检查：
   - P6 页散点图正常渲染；
   - `ScatterNumberTransactions >= 100` 仍在；
   - 文本框全文仍在且一屏可读；
   - 没有“视觉对象无法显示”等错误。
5. 截 `P6_Reopened.png`。

## 9. 记录最终文件哈希

在 Git Bash 执行：

```bash
sha256sum "workspaces/R5_P6/v1_P6.pbix"
```

把最终 SHA-256 发给我；同时说明：
- 导出比对是否 PASS；
- 是否有任何偏离（例如 Desktop 版本、PBIR 打开问题、Tooltip 改动）；
- 四类截图是否齐全。

## 10. 验收勾选

- [ ] P6 页打开，散点图正常渲染，约 70 个气泡。
- [ ] X=`ScatterNumberTransactions`、Y=`ScatterAverageAmount`、Details=`CATEGORY` 未变。
- [ ] 颜色渐变仍为 `Scattersumamount`，`#fae99f`→`#be4a47`（或界面等价显示）。
- [ ] 视觉筛选 `ScatterNumberTransactions >= 100` 仍在；页面/报表筛选为空。
- [ ] 导出 CSV 为 70 行，`compare_p6_export.py` 输出 PASS。
- [ ] 文本框已删除占位并粘贴 245 词终稿，全文一屏可见、无滚动、无遮挡。
- [ ] 保存、关闭、重开均正常。
- [ ] 四类截图 + 导出 CSV 已保存到 `workspaces/R5_P6/`。
- [ ] 最终 `v1_P6.pbix` SHA-256 已记录。

## 11. 完成后

把结果发我。我会：
1. 复核 `git status`，只暂存关键文件；
2. 再跑 `query_logs.py --check --summary` 与 `verify_cw3_repo.py`；
3. 提交并 push 到 `role/M5`，再给你固定提交链接。

在你确认前，我不会提交或推送。
