# Risk Analysis in Banking & Financial Services

> Aggregate customer data via SQL, profile risk statistically, and visualize
> in Power BI.

**Affiliation:** Self project
**Dates:** January 2025 – February 2025
**Status:** `done`

## Story

- **Problem.** Build a customer-level risk view that an analyst could use to
  spot concentrations and outliers across 20+ behavioural features.
- **Data.** Synthetic / public banking dataset. See
  `datasets/banking-risk.md` (to be added).
- **Method.** SQL aggregation in MySQL → exploratory stats (regression,
  correlation, probability fits) in Python → Power BI dashboards.
- **Result.** Dashboards covering credit, transaction, and demographic risk
  metrics, fed by a repeatable pandas pipeline.
- **Limits.** No live scoring; static snapshot rather than streaming pipeline.

## Notebooks

| # | Notebook | Purpose |
| --- | --- | --- |
| 01 | `sql_extraction.ipynb` | Run SQL queries (`sql/`) and pull tables into pandas. |
| 02 | `eda.ipynb` | Distributions, correlations, missingness. |
| 03 | `statistical_analysis.ipynb` | Regression, correlation tests, distribution fits. |
| 04 | `risk_modeling.ipynb` | Score customers, segment by risk band. |
| 05 | `dashboard_prep.ipynb` | Export the gold tables Power BI consumes. |

## Layout extras (vs. the standard template)

- [`sql/`](sql/) — versioned SQL queries used by `01_sql_extraction.ipynb`.
- [`reports/`](reports/) — Power BI `.pbix` files live here once they exist.

## Reproduce

```bash
uv sync
make data       # runs sql/*.sql and lands tables in data/raw/
make features
make train
make eval
```
