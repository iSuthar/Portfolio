# Flight Delay Analysis & Prediction

> Predict flight delays from historical schedule and weather data.

**Affiliation:** Hostel Affairs Council, IIT Roorkee
**Dates:** June 2025
**Status:** `done` (resume claim: 85% accuracy on 50k+ records)

## Story

- **Problem.** Airline delays are costly and weather-driven. Predict whether a
  flight will be delayed using public schedule data and weather features.
- **Data.** ~50,000 historical flight records joined with weather observations.
  See `datasets/flight-delay.md` for source and licence (to be added).
- **Method.** Tabular ML — feature engineering on time/airport/weather signals,
  hyperparameter tuning over standard classifiers.
- **Result.** 85% prediction accuracy on held-out flights.
- **Limits.** Single-season data; airport coverage uneven; weather lookup is
  point-in-time, not forecast.

## Notebooks

| # | Notebook | Purpose |
| --- | --- | --- |
| 01 | `data_acquisition.ipynb` | Pull flight + weather data, save to `data/raw/`. |
| 02 | `eda.ipynb` | Distributions, missingness, delay rates by airport/time. |
| 03 | `feature_engineering.ipynb` | Build the feature table in `data/processed/`. |
| 04 | `modeling.ipynb` | Train & tune classifiers; persist to `models/`. |
| 05 | `evaluation.ipynb` | Headline metrics, error analysis, figures to `reports/figures/`. |

## Reproduce

```bash
uv sync
make data       # 01
make features   # 02-03
make train      # 04
make eval       # 05
```
