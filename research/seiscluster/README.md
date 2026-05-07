# seiscluster — CAE-based icequake clustering

> Unsupervised clustering of icequake events from Antarctic seismic data
> using a convolutional autoencoder + downstream clustering on the latent space.

**Affiliation:** Department of Earth Sciences, IIT Roorkee
**Advisor:** Vipul Silwal
**Started:** June 2025 (ML Research Internship)
**Status:** `experiments` — ongoing thesis-grade work

## Why this is here

The active codebase, data, and notebooks live outside this repo, in their own
working tree:

> **Working directory:** `~/Projects/ice/package/`

This folder is a **portfolio entry point**, not the project itself. It exists
so the portfolio surfaces the research without duplicating the code.

When the work is paper-ready, the relevant artifacts (manuscript, figures,
final config bundle, headline results) get pulled into this folder under the
[`research/_template/`](../_template/) layout.

## What's been done

- Processed 50,000+ seismic events from a 15-day Antarctica dataset.
- Automated event detection at 95%+ accuracy.
- Built a convolutional autoencoder for latent-feature extraction.
- Downstream clustering with GMM and K-Means on the CAE latent space.

## Headline numbers

| Approach | Metric | Score | Notes |
| --- | --- | --- | --- |
| CAE + GMM/K-Means | event representation gain | +75% | vs. raw-feature baseline |
| Contrastive baseline (XCorr) | val / test | 0.70 / 0.83 | known leaky split — bar to beat |

## Next milestones

- Beat the contrastive XCorr baseline on a non-leaky split.
- Stabilize a config-driven pipeline so each experiment is one YAML file.
- Draft the manuscript in `paper/` once results are stable.

## Pointers

- **Code:** `~/Projects/ice/package/`
- **Context log:** `~/Projects/ice/package/<context>.md` (working notes)
- **Advisor contact:** vipul.silwal@es.iitr.ac.in
