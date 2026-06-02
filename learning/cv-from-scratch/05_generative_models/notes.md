# Phase 5 — Generative Models (L65–71)

## Lectures
- L65: Autoencoder from scratch — intuition + coding (60 min)
- L66: Variational Autoencoder (VAE) from scratch — intuition + coding
- L67: Full compilation — Autoencoder + VAE (re-watch reference)
- L68: Diffusion model (DDPM) Part 1 — theory and intuition
- L69: Diffusion model (DDPM) Part 2 — coding from scratch ← graduation candidate
- L70: Full DDPM compilation (re-watch reference)
- L71: JEPA paper — Joint Embedding Predictive Architecture (Yann LeCun)

## Key concepts

## Generative model comparison

| Model | Latent space | Training objective | Strength |
|---|---|---|---|
| Autoencoder | Deterministic | Reconstruction loss | Feature compression |
| VAE | Probabilistic (Gaussian) | ELBO (recon + KL) | Smooth interpolation, generation |
| DDPM | Noise schedule | Denoising score matching | High-quality image generation |
| JEPA | Embedding prediction | Predict masked patch embeddings | Self-supervised, no pixel reconstruction |

## Code snippets / gotchas
