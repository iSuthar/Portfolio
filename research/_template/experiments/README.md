# Experiments

Each experiment = one config in `configs/` + one output directory in `runs/`.

## Conventions

- **Configs are committed** — `configs/<exp-name>.yaml`. They are the record of
  what you ran.
- **Runs are not committed** — `runs/<exp-name>/<timestamp>/` is gitignored.
  Each run dir holds the trained weights, metrics, and logs.
- **Logs are not committed** — `logs/` is for raw stdout, tensorboard events, etc.
- **Naming** — `<topic>_<variant>_<date>.yaml` (e.g., `cae_baseline_2026-05.yaml`).

## Index

| Config | Date | Headline result | Notes |
| --- | --- | --- | --- |
| _none yet_ | | | |
