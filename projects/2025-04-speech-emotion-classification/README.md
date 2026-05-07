# Speech Emotion Classification

> End-to-end ML pipeline for multi-class emotion detection on speech audio.

**Affiliation:** Hostel Affairs Council, IIT Roorkee
**Dates:** April 2025 – May 2025
**Status:** `done` (resume claim: 92% accuracy on multi-class emotion detection)

## Story

- **Problem.** Classify speaker emotion from raw audio — relevant for call
  analytics, accessibility, and human-computer interaction.
- **Data.** 10,000+ speech samples across multiple emotion classes. Source and
  licence: see `datasets/speech-emotion.md` (to be added).
- **Method.** Extract MFCC + spectral features, then compare classical
  models (SVM, Random Forest) with a CNN on the spectrogram representation.
  Hyperparameter tuning on each.
- **Result.** 92% accuracy on held-out samples; ~30% reliability gain after
  tuning vs. defaults.
- **Limits.** Class balance varies by source; cross-corpus generalization
  not tested.

## Notebooks

| # | Notebook | Purpose |
| --- | --- | --- |
| 01 | `data_exploration.ipynb` | Listen to samples, check class balance, durations. |
| 02 | `feature_extraction.ipynb` | MFCC + spectral features → `data/processed/`. |
| 03 | `classical_models.ipynb` | SVM, Random Forest baselines. |
| 04 | `deep_learning.ipynb` | CNN on log-mel spectrograms. |
| 05 | `evaluation.ipynb` | Confusion matrices, per-class metrics, figures. |

## Reproduce

```bash
uv sync
make data
make features
make train
make eval
```
