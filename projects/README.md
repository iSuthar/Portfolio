# Projects

Self-contained, end-to-end portfolio projects. Each project tells a complete
story: problem → data → method → result → write-up.

## Starting a new project

```bash
cp -r _template $(date +%Y-%m)-<slug>
cd $(date +%Y-%m)-<slug>
uv sync
```

Naming: `YYYY-MM-<slug>` keeps things in chronological order without effort.

## Index

| Project | Status | One-liner |
| --- | --- | --- |
| [2025-06 — Flight Delay Prediction](2025-06-flight-delay-prediction/) | done | Predict flight delays from schedule + weather data (85% acc, 50k+ records). |
| [2025-04 — Speech Emotion Classification](2025-04-speech-emotion-classification/) | done | Multi-class emotion detection on 10k+ speech samples (92% acc). |
| [2025-01 — Banking Risk Analysis](2025-01-banking-risk-analysis/) | done | SQL-driven customer risk profiling with Power BI dashboards. |
