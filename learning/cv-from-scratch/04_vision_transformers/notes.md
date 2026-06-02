# Phase 4 — Vision Transformers & VLMs (L18–19, L31–55)

## Lectures
- L18: Intro to Vision Transformer (ViT) — image as 16×16 words
- L19: Coding ViT from scratch in PyTorch
- L31: New series — Transformers for Vision and Multimodal LLMs
- L32: How transformers took over CV — CNN's long-range dependency struggle
- L33: Journey of a single token — intro to LLMs
- L34: RNNs to Transformers — intro to attention
- L35: Self-attention — simplified implementation
- L36: Q, K, V intuition — self-attention with trainable weights
- L37: Causal / masked self-attention
- L38: Multi-head attention
- L39: Implementing multi-head attention with tensors (no loops)
- L40: GPT-3 175B parameter count walkthrough
- L41: Build ViT from scratch — intuition + coding
- L42: ViT paper dissection
- L43: Intro to Vision Language Models (VLM)
- L44: Contrastive learning for VLMs
- L45: Build NanoVLM from scratch ← graduation candidate
- L46: Coding DeiT from scratch
- L47: DeiT paper dissection
- L48: Intro to Swin Transformer
- L49: Input/output/filter dimensions in 2D convolution
- L51: Swin Transformer paper dissection
- L52: VisualBERT paper dissection
- L53: Coding Swin Transformer from scratch
- L56: DETR intuition
- L57: Coding DETR
- L58: Segment Anything Model (SAM) intro
- L59: TimeSformer from scratch — ViT for videos
- L62: Flamingo paper dissection
- L63: Flamingo VLM — architecture + inference
- L64: LLaVA paper dissection

## Key concepts

## Transformer building blocks

| Component | Role |
|---|---|
| Patch embedding | Splits image into fixed-size patches, projects to embedding dim |
| Positional encoding | Injects spatial information |
| Multi-head self-attention | Captures long-range dependencies |
| MLP / FFN | Per-token transformation |
| CLS token | Global representation for classification |

## Code snippets / gotchas
