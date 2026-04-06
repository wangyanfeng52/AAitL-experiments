# AAitL 论文补实验执行报告（当前状态）

## 执行摘要

在当前仓库状态下，仅完成 **Phase 1（环境与数据审计）**。Phase 2~4 因关键资源缺失而阻塞，未执行任何会导致伪造数据的替代流程。

## 各阶段状态

- ✅ Phase 1：完成，见 `reports/audit_report.md`
- ⛔ Phase 2：阻塞（无表格源数据、无绘图脚本）
- ⛔ Phase 3：阻塞（无 IFEval 输入、无双 judge API 配置、无统计脚本）
- ⛔ Phase 4：阻塞（依赖前述阶段产物）

## 输出目录占位

已创建以下目录，等待真实实验产物填充：

- `results/tables/`
- `results/figures/`
- `results/statistics/`
- `results/raw_outputs/`

## 下一步（拿到资源后可立即执行）

1. 接入 IFEval verifier，先跑 541 样本全量。
2. 固定 seed=42/52/62 进行多次实验并聚合均值±方差。
3. 接入 DeepSeek + GPT 双 judge，计算一致性与 low-score ratio。
4. 进行 bootstrap 显著性检验（报告置信区间与 p 值）。
5. 统一导出 publication 级图表与 LaTeX/Word 表格。
