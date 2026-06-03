# Data Science Portfolio — Ankit Suthar

A working record of my journey in data science: what I'm learning, what I'm
building, and what I'm thinking about.

## Highlights

| Work | Headline result | Where |
| --- | --- | --- |
| **CAE-based icequake clustering** _(IIT Roorkee, ongoing thesis)_ | 50k+ events, 95%+ detection, +75% representation gain via CAE latents | [`research/seiscluster/`](research/seiscluster/) |
| **Speech emotion classification** | 92% accuracy on 10k+ samples (MFCC + CNN) | [`projects/2025-04-speech-emotion-classification/`](projects/2025-04-speech-emotion-classification/) |
| **Flight delay prediction** | 85% accuracy on 50k+ flight × weather records | [`projects/2025-06-flight-delay-prediction/`](projects/2025-06-flight-delay-prediction/) |
| **Banking risk analysis** | SQL-driven customer risk profiling + Power BI dashboards | [`projects/2025-01-banking-risk-analysis/`](projects/2025-01-banking-risk-analysis/) |

## Layout

| Folder | What lives here |
| --- | --- |
| [`about/`](about/) | Who I am — CV, bio, contact. |
| [`learning/`](learning/) | Coursework, book exercises, Kaggle scratch work, drills. Short-lived, dense. |
| [`projects/`](projects/) | Self-contained, end-to-end portfolio projects. Copy `_template/` to start one. |
| [`research/`](research/) | Long-lived, paper-style work. Includes `paper/` and `experiments/`. |
| [`writing/`](writing/) | Blog posts, paper reviews, long-form study notes. |
| [`talks/`](talks/) | Slide decks, posters, conference material. |
| [`tools/`](tools/) | Reusable snippets and templates that span projects. |
| [`datasets/`](datasets/) | Pointers to where datasets actually live (never raw data). |
| [`environments/`](environments/) | Shared conda / docker / uv environments. |

The shared `uv` baseline lives in
[`environments/portfolio/`](environments/portfolio/) for notebook work and
cross-project scripts.

## How to start a new project

```bash
cp -r projects/_template projects/$(date +%Y-%m)-<slug>
cd projects/$(date +%Y-%m)-<slug>
uv sync
```

Use `research/_template/` instead when the work is paper-shaped (long-lived,
multiple experiments, a manuscript).

## Conventions

- **Date prefix folders.** Project slugs look like `2026-05-titanic-baseline/`.
- **Data is never committed.** `data/raw/` is gitignored; only `.gitkeep` lives there.
- **Notebooks are numbered.** `01_eda.ipynb`, `02_features.ipynb`, …
- **`src/` is a real package.** Logic moves out of notebooks once it's stable.

For the full operating manual — when to start a new folder, when to graduate
work, what "done" looks like, and what to maintain on what cadence — see
[`MAINTAINING.md`](MAINTAINING.md).

For the day-to-day flow of pushing changes to GitHub — first-time setup, the
3-line update loop, and how to recover when things go wrong — see
[`GITHUB.md`](GITHUB.md).

For the strategic playbook — what "state-of-the-art work" realistically means
from where I'm standing, what to read, what to ignore, and 24-month
milestones — see [`about/journey.md`](about/journey.md).
