# Blockers（阻塞项）

> 依据要求：缺失资源必须写入本文件。

## P0 阻塞（必须先补齐）

1. **缺失可执行实验代码**
   - 无训练、推理、评测、作图、统计检验脚本。

2. **缺失输入数据与基准结果**
   - 无 IFEval 541 样本输入。
   - 无表1/表2来源 csv/json。
   - 无历史 raw outputs。

3. **缺失模型/接口凭据**
   - 无 DeepSeek/GPT 评审接口配置。
   - 无 API key 与调用参数规范。

4. **缺失复现规范**
   - 无环境依赖文件（`requirements.txt` / `environment.yml` / `pyproject.toml`）。
   - 无随机种子和统计检验配置说明。

## 解除阻塞建议（按优先级）

1. 补充最小可运行代码骨架：`run_eval.py`、`run_if_eval.py`、`plot_results.py`、`bootstrap_test.py`。
2. 提供论文原始输入与中间输出，至少包含：
   - `data/ifeval_541.jsonl`
   - `results/source/table1.csv`, `results/source/table2.csv`
   - `results/source/judges/*.jsonl`
3. 提供 `.env.example`（不含真实密钥）和调用配额说明。
4. 提供环境锁定文件和一键复现实验命令。
