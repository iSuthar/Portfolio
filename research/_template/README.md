# &lt;Research Title&gt;

> One-line problem statement.

## Status

Stage: `proposal` | `experiments` | `writing` | `submitted` | `published`

## Layout

```
data/{raw,interim,processed}/
notebooks/
src/                              # importable package
models/
reports/figures/
tests/
paper/                            # manuscript (LaTeX or markdown)
experiments/
├── configs/                      # one YAML per run; checked in
├── runs/                          # per-run output dirs (gitignored)
└── logs/                          # stdout / training logs (gitignored)
pyproject.toml
Makefile
```

## Why this exists separately from `projects/`

A research entry differs from a project in three ways:

1. There is a **manuscript** (`paper/`).
2. There are **many experiments**, each with a config, that need to be
   reproducible months later (`experiments/configs/` is the source of truth).
3. The **timeline is long** — the work spans iterations, not a single sprint.

## Reproduce a single experiment

```bash
uv sync
uv run python -m src.models.train --config experiments/configs/<name>.yaml
```

## Headline results

| Experiment | Metric | Score | Notes |
| --- | --- | --- | --- |
| _none yet_ | | | |
