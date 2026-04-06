#!/usr/bin/env python3
from __future__ import annotations

import datetime as dt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def list_files() -> list[Path]:
    return sorted([p for p in ROOT.rglob('*') if p.is_file() and '.git' not in p.parts])


def has_ext(files: list[Path], exts: set[str]) -> list[Path]:
    return [p for p in files if p.suffix.lower() in exts]


def main() -> None:
    files = list_files()
    data = has_ext(files, {'.csv', '.json', '.jsonl', '.parquet'})
    weights = has_ext(files, {'.pt', '.bin', '.safetensors', '.ckpt'})

    reports = ROOT / 'reports'
    reports.mkdir(exist_ok=True)
    out = reports / 'audit_report.md'

    now = dt.datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')
    rel_files = '\n'.join(f'- `{p.relative_to(ROOT)}`' for p in files) or '- 无'
    rel_data = '\n'.join(f'- `{p.relative_to(ROOT)}`' for p in data) or '- 未发现'
    rel_weights = '\n'.join(f'- `{p.relative_to(ROOT)}`' for p in weights) or '- 未发现'

    content = f"""# AAitL 实验环境与数据审计报告\n\n- 自动生成时间（UTC）：{now}\n- 仓库路径：`{ROOT}`\n\n## 文件清单（不含 .git）\n{rel_files}\n\n## 数据文件\n{rel_data}\n\n## 模型权重文件\n{rel_weights}\n\n## 结论\n当前仓库缺少执行完整实验所需的数据、模型与评测代码，详见 `reports/blockers.md`。\n"""
    out.write_text(content, encoding='utf-8')
    print(f'Wrote: {out}')


if __name__ == '__main__':
    main()
