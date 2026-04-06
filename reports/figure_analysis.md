# AAitL 实验图结构解析（仅结构，不含OCR数值）

> 输入：用户上传的多张论文结果图（柱状图 + 表格截图）。
> 
> 输出目标：识别实验类型并抽取后续可填数值的 schema。

## 1. 图与实验内容对应关系

按你上传顺序编号：

1. **图1：Overall Comparison on Main Benchmarks（柱状图）**
   - 类型：**表1（Overall结果）的图形版**。
   - 内容：8个模型在 4 个主基准上的 Overall 对比。

2. **图2：表1截图（中文标题“不同模型在主要测试集上的 Overall 结果”）**
   - 类型：**表1（Overall结果）本体**。

3. **图3：Comparison with External Baselines（柱状图）**
   - 类型：**外部基线比较**。
   - 内容：Full-AAitL 与 Self-Instruct / Evol-Instruct / Rand-Exp / Diff-Only 比较。

4. **图4：Ablation Study Results（柱状图）**
   - 类型：**消融实验**。
   - 内容：Baseline、w/o Critic、w/o Filter、Full-AAitL。

5. **图5：Pairwise Win Rate: Full-AAitL vs. All Baselines（三联图）**
   - 类型：**pairwise 实验**。
   - 内容：按数据集展示 Full-AAitL 对各基线的 win rate（含0.5参考线）。

6. **图6：表2截图（中文标题“Full-AAitL 相对各基线模型的 Pairwise 汇总结果”）**
   - 类型：**pairwise 表格汇总（表2）**。

7. **图7：四子图（Correctness / Constraint Follow / Faithfulness / Clarity/Structure）**
   - 类型：**维度分析**。
   - 内容：在 Stress-Core 与 Stress-Full 上，按维度拆分比较模型表现。

8. **图8：显著性结论表（√/×）**
   - 类型：**统计检验结果汇总**（pairwise与low-score ratio下降显著性）。

9. **图9：双 Judge 一致性分析表（DeepSeek-V3 vs GPT-4o-mini）**
   - 类型：**双评审一致性分析**。

## 2. 结构信息抽取

## 2.1 模型名称（统一规范）

- Baseline
- w/o Critic
- w/o Filter
- Full-AAitL
- Self-Instruct
- Evol-Instruct
- Random-Expansion（图中有时写作 Rand-Exp）
- Difficulty-Only（图中有时写作 Diff-Only）

## 2.2 数据集名称（统一规范）

- IFEval-Judge
- IFEval-Public
- Stress-Core
- Stress-Full

## 2.3 指标名称（统一规范）

- Overall（Avg. Overall Score）
- Pairwise（Pairwise Win Rate，Full-AAitL vs baseline）
- Low-score ratio（低分比例；图8以“低分比例下降”显著性形式出现）
- 维度指标（图7）：
  - Correctness
  - Constraint Follow
  - Faithfulness
  - Clarity/Structure

## 3. 已生成结构化文件

- `results/source/table1_schema.json`
  - 用于表1（Overall）以及与之对应的外部基线/消融分组映射。
- `results/source/table2_schema.json`
  - 用于表2（Pairwise）并扩展了显著性矩阵与双Judge一致性表头结构。

## 4. 说明

- 本次严格按你的要求：**仅提取结构，不做OCR具体数值录入**。
- 后续你可直接按 schema 填充值，自动生成 csv/json/latex 表格。
