# &lt;Project Title&gt;

> One-line description: what problem, what data, what result.

## Status

Stage: `exploration` | `modeling` | `write-up` | `done`

## Story

- **Problem.** Why this matters and what success looks like.
- **Data.** Source, size, licensing. (Pointer; raw data is not committed.)
- **Method.** What you tried and why.
- **Result.** Headline number(s), with a comparison baseline.
- **Limits.** What you didn't do and what's still wrong.

## Layout

```
data/{raw,interim,processed}/   # gitignored — only .gitkeep is committed
notebooks/                       # numbered: 01_eda, 02_features, 03_model
src/                             # importable package: data, features, models, eval, viz
models/                          # saved artifacts (gitignored)
reports/figures/                 # plots used in the write-up
tests/
pyproject.toml                   # uv-managed dependencies
Makefile                         # `make data`, `make train`, `make report`
```

## Reproduce

```bash
uv sync
make data
make train
make report
```
