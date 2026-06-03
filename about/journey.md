# Data Science Journey — A Guide for Ankit

> **Goal stated:** *"I want to work on SOTA problems, like the big labs are
> working on."*
>
> **Specifically:** "How models understand, the brain, intelligence."

This document is a working playbook, not a static plan. The field changes
weekly; the **strategy** below is built to stay valid even when the specific
techniques don't.

Re-read it every six months. Update it when something here turns out to be
wrong.

> **Revision note (2026-05-07):** The first draft of this doc was built
> around a "geophysics × ML" framing because of the seiscluster thesis.
> That framing has been retired — geophysics is not the career direction.
> The new anchor is **mechanistic interpretability** ("mech interp"):
> understanding what's happening inside neural networks. The seiscluster
> work remains a valuable portfolio artifact, but is no longer strategic.

---

## TL;DR

1. Your target is **research engineer / scientist at a frontier lab**
   (Anthropic / DeepMind interp / Apollo / Goodfire / similar). This is a
   5–10 year arc from where you are. Be honest about the distance.
2. Your specific lane is **mechanistic interpretability**. Of all frontier
   ML lanes, this is the friendliest for someone in your position: minimal
   compute, public-artifact-driven hiring, well-defined self-study
   pathway.
3. The path is: self-study (Nanda tutorials → ARENA) → reproductions →
   public posts → MATS scholar → research engineer role. None of these
   steps require a PhD or a top-CGPA transcript. Each requires *artifacts*.
4. Reproduce > read. Build > consume. Public > private. Forever.

---

## Part 1 — Read your starting position honestly

You don't pick a strategy in a vacuum. You pick one given where you actually
are.

**What you have going for you:**
- You're already doing real research (the seiscluster thesis with Vipul
  Silwal). That's a non-trivial reference point and a publishable artifact.
- Three end-to-end project artifacts on the resume that demonstrate range
  (tabular ML, audio DL, SQL/BI).
- A clear, durable interest in understanding rather than just deploying —
  this is exactly the temperament that interp research selects for.
- Time. You're early. You can compound.

**Constraints that shape strategy:**
- CGPA closes some doors (top-10 ML PhD direct admits) and not others
  (research engineer roles, MATS, Anthropic / DeepMind interp hiring,
  RA work). The interp pathway routes around the credential bottleneck.
- You're not in the Bay Area / not at a frontier lab. You can't compete on
  insider knowledge. You **can** compete on focus and depth.
- You're solo. No lab group, slow feedback loops. Build deliberate
  substitutes (LessWrong / Alignment Forum, Twitter/X, the mech interp
  Discord communities).
- Your portfolio today contains zero interp work. That's a real gap, but
  it's the gap that the next 6–12 months close.

The strategy below maximizes the first list and routes around the second.
**Most generic data science advice assumes someone in different
circumstances.** Be skeptical of it. The mech interp lane has its own,
better-targeted advice.

---

## Part 2 — What "frontier lab work" actually means

"SOTA work" is fuzzy. "Big labs" is fuzzy. Concretely you're aiming at:

| Target | What they do | Interp roles | Realistic for you? |
| --- | --- | --- | --- |
| **Anthropic** | Frontier model R&D, alignment, interpretability | Yes — large interp team | Yes (5–7 yr arc) |
| **DeepMind** | Broad research, RL, science, alignment | Yes — Nanda's interp team | Yes (5–7 yr arc) |
| **Apollo Research** | Interp for safety | Yes — small focused team | Yes (3–5 yr arc, easier entry) |
| **Goodfire AI** | Commercial interp / model editing | Yes — interp is the product | Yes (2–4 yr arc) |
| **Redwood Research / METR** | Independent alignment research | Yes — small | Yes via MATS (2–4 yr) |
| **OpenAI** | Frontier R&D, less interp focus | Smaller interp surface | Possible, less aligned with your interest |
| **Independent researcher** (post-MATS) | Solo / small grant work | Yes — many people do this | Yes (2–3 yr arc) |

**Most likely first stop is not Anthropic itself** — it's MATS, Apollo, an
interp-friendly startup, or independent grant-funded work. From any of
those, the move to a top-tier lab in 2–3 more years is realistic. People
make this jump every year.

---

## Part 3 — Why mech interp is the right pick for you

This is the most important section. Read it carefully.

**Compute requirements are low.** Foundation interp work happens on small
models — GPT-2 small, Pythia, sometimes Llama-7B. A single consumer GPU,
Colab, or Lambda Labs spot instances are enough. Compare to LLM training
which needs millions of dollars of compute.

**Hiring is artifact-driven.** Anthropic's interp team has published
extensively about who they hire and how. Public posts on LessWrong, github
contributions to TransformerLens / SAELens / nnsight, and reproductions of
known papers count more than transcripts. CGPA is barely a factor.

**The self-study pathway is the most concrete in all of frontier ML.**
There's a roughly canonical curriculum:
1. Neel Nanda's "A Comprehensive Mechanistic Interpretability Explainer"
   (~hours of reading + practice).
2. ARENA program (Alignment Research Engineer Accelerator) — 8-week
   intensive, runs multiple times a year, free, online.
3. Reproduce one of: "A Mathematical Framework for Transformer Circuits",
   "Toy Models of Superposition", "Towards Monosemanticity"
   (sparse autoencoders).
4. Apply to MATS (ML Alignment & Theory Scholars) — paid, mentored
   research. Many people go MATS → Anthropic / Apollo / Redwood.

**The community is welcoming and public-facing.** Interp researchers
overwhelmingly publish on LessWrong and the Alignment Forum, often with
full code. The norm is openness. Twitter/X has a tight community
(@neelnanda5, @ch402, @anthropic, @apollo_research, etc.) that engages
substantively with new researchers.

**It rewards depth over breadth.** One good interp paper > ten reproductions
of trendy LLM papers. The field is small enough that good work gets noticed.

---

## Part 4 — The four capabilities to compound on

Stop thinking about "skills to learn." Think about **capabilities**. Four
matter, with interp-specific framing.

### 4.1 Math & ML fundamentals

For interp, math fluency matters more than for applied ML. You should be
able to derive (not memorize):

- **Linear algebra: heavy.** SVD, eigendecomposition, why directions matter
  in residual streams. Interp is largely linear algebra applied to neural
  net activations.
- Probability: information theory (KL, mutual info), Bayesian thinking.
- Optimization: gradient descent, what features get learned and why.
- Classical ML: when linear probes work, what features they detect.
- Deep learning: backprop by hand, attention math, transformer architecture
  cold (you should be able to draw GPT-2's forward pass on a whiteboard).

**How to build this:** *Don't* work through a generic ML book end-to-end.
Instead, work through Nanda's transformer math materials and the
"Mathematical Framework for Transformer Circuits" paper until you can
implement transformers from scratch and explain every operation.

### 4.2 Engineering fluency

You should be reflexively good at:
- **PyTorch + hooks.** Forward hooks, backward hooks, attention pattern
  extraction, intermediate activation capture. This is interp's core
  engineering loop.
- **TransformerLens** (Nanda's library) — the standard interp library.
  Learn it cold. Contribute to it eventually.
- **nnsight** — newer alternative for interp on bigger models. Worth
  knowing.
- **SAELens** — sparse autoencoder library. SAEs are very hot right now.
- HuggingFace Transformers — for any model you don't load via TLens.
- Git, basic Linux, single-GPU experiment hygiene (wandb, hydra optional
  but nice).

**How to build this:** force every project from now on to use
TransformerLens. Reproduce one published interp result per quarter end-to-
end. The engineering muscle is built in the doing, not the reading.

### 4.3 Research craft

The skill nobody teaches:
- **Reading interp papers.** First pass: figures + abstract + headline
  claim. Second pass: method, with notes. Third pass: re-implement the
  key experiment. Most interp papers are short and re-implementable.
- **Writing for LessWrong / Alignment Forum.** This is where most interp
  results land before they hit arXiv. The norm is: clear figures,
  reproducible notebook, explicit limitations. Study posts you admire,
  copy their structure.
- **Figure-making.** Interp papers live or die on figures. Study Anthropic's
  interpretability blog posts (the circuits thread, "Toy Models", etc.)
  for the gold standard. Plotly + custom matplotlib is the toolkit.
- **Choosing what to work on.** Heuristic for interp: pick problems where
  (a) the model behavior is reproducible, (b) the result would tell you
  something about how a frontier model works, (c) you can get a first
  signal in a week. The published "open problems" lists from Anthropic
  and Apollo are gold.

### 4.4 Distribution

Your work doesn't matter if no one sees it. For interp this is non-
optional:
- **GitHub.** Public repos with clean READMEs and reproducible notebooks.
- **LessWrong / Alignment Forum.** Post one substantive thing per quarter.
  Even a paper reproduction with original commentary counts.
- **Twitter/X.** Follow the interp community (~30 accounts). Reply
  substantively. Share your work when you have something. Don't post takes;
  post artifacts.
- **MATS application.** This is itself a distribution event — your
  application package becomes evidence read by senior researchers.

---

## Part 5 — The information diet

> "The field changes every day."

True, and it's a trap. Read better, not more.

### What to read

**Lane 1 — Mechanistic interpretability** (your core):
- arXiv `cs.LG` filtered by interp authors and keywords (use arxiv-sanity).
- LessWrong `Interpretability` tag, Alignment Forum.
- Anthropic research blog, DeepMind interp papers, Apollo Research outputs.
- Follow on Twitter/X: Neel Nanda, Chris Olah, Sam Marks, Adam Jermyn,
  Sarah Schwettmann, Jacob Steinhardt, Kim Stachenfeld (NeuroAI bridge),
  the Anthropic / DeepMind / Apollo accounts.

**Lane 2 — Foundation ML for context** (you need this to read interp):
- Transformers from scratch (Karpathy's nanoGPT, Lilian Weng's blog).
- Scaling laws, training dynamics — one survey per quarter.

**Lane 3 — NeuroAI / cognitive science** (your "the brain" interest):
- Daniel Yamins (Stanford), James DiCarlo (MIT), Tenenbaum group.
- Cosyne / NeurIPS NeuroAI workshops.
- Lilian Weng's blog occasionally crosses into this.

That's the budget. **Three lanes.** You can't track LLMs, agents, RL,
robotics, multimodal, *and* interp — pick three.

### How to read

| Frequency | Practice |
| --- | --- |
| **Daily — 30 min** | Skim arXiv interp listings + LessWrong front page. Star, don't read. |
| **Weekly — 2 hours** | Pick 1–2 starred items, do a real first-pass read (figures + method). One file per paper in `writing/paper-reviews/`. |
| **Monthly — half a day** | Reproduce *one figure* from one paper. Notebook in `learning/exercises/`. |
| **Quarterly — a weekend** | Reproduce a full paper end-to-end, public repo, write-up on LessWrong or your blog. |

That rhythm produces ~4 quarterly reproductions + 12 monthly figure
reproductions + 50 paper notes per year. **In two years that's a
publishable interp portfolio.** The bottleneck is consistency, not
insight.

### What to ignore

- Hype cycles for non-interp techniques. Mamba, the latest reasoning model,
  whichever benchmark just got beat — interesting, irrelevant.
- LinkedIn data science roadmaps. Wrong destination.
- "Build a custom GPT-style chatbot" tutorials. You're not aiming at
  applied ML.
- Twitter/X drama about benchmarks, scaling debates, who scooped whom.
- LessWrong philosophical rabbit holes that don't have code attached.

---

## Part 6 — Cadence (your operating system)

| Cadence | Practice | Lives in |
| --- | --- | --- |
| **Daily** | 30 min reading. 2+ hours of focused work on interp / thesis. | `learning/exercises/`, thesis dir |
| **Weekly** | One paper-review file. One commit. One outreach (substantive reply to a researcher, share a result). | `writing/paper-reviews/` |
| **Monthly** | Reproduce one figure from one paper. Update CV. | `learning/exercises/` |
| **Quarterly** | One full paper reproduction with public repo + LW post. Pitch advisor on next thesis milestone. | `writing/blog/`, public repo |
| **Yearly** | One MATS application (or follow-up). Tag portfolio (`v2026`). Re-read this doc and revise it. | `talks/`, this file |

---

## Part 7 — 24-month milestones (the new ones)

These replace the geophysics-flavoured milestones in the previous draft.
They're plausible from your current position, not aspirational fantasy.

**Months 0–6 (now → late 2026)**
- Finish Neel Nanda's mech interp tutorial sequence end-to-end.
- Reproduce one canonical paper figure (recommended: induction heads from
  "A Mathematical Framework for Transformer Circuits"). Public notebook.
- Beat the seiscluster XCorr baseline on a clean split. Lock in the thesis
  result and submit it to a workshop or preprint server. **This is your
  first published research artifact.**
- Publish portfolio publicly on GitHub. Pin seiscluster + the three resume
  projects + your first interp reproduction.

**Months 6–12 (early–mid 2027)**
- Apply for ARENA next cohort if not already done. Apply for MATS for the
  next cycle.
- Complete one substantive interp project (e.g., reproduce a published SAE
  result on a new model, write up findings). Post on LessWrong /
  Alignment Forum.
- Open a contribution PR to TransformerLens or SAELens.
- One blog post that gets ≥100 reads — typically a paper reproduction or
  a clear explainer of a tricky interp concept.

**Months 12–24 (mid 2027 → 2028)**
- MATS scholar (if accepted) — this is a major path-changing event.
- OR: a co-authored interp paper with someone in the community (RA work,
  online collaboration, your advisor + an interp researcher).
- OR: an original small interp result published independently on
  LessWrong / arXiv. Even a negative result with clean methodology counts.
- Apply to research engineer roles at Anthropic / Apollo / Goodfire / DM
  interp / Redwood. CGPA is not their primary filter.

**Beyond month 24:** the question "am I doing frontier interp work?" stops
being hypothetical. You'll have papers, repos, and a community presence.
Recalibrate then.

---

## Part 8 — Anti-patterns to watch for

- **Project hopping.** Your seiscluster thesis is the headline through end-
  of-degree. Don't drop it; finish it and publish.
- **Trying to "build an LLM from scratch."** Wrong arena. Karpathy's
  nanoGPT is fine as a learning exercise — don't make it a project.
- **Reading without reproducing.** Reading 50 interp papers is easier than
  reproducing one. The latter teaches more. Force the ratio.
- **LessWrong philosophical spirals.** The forum has a high signal-to-
  noise on interp code, low signal-to-noise on AI safety meta-discussion.
  Stay on the code side.
- **Performative learning.** "Just finished X course!" with no artifact.
  Skip the announcement; ship the artifact.
- **Optimizing for the wrong metrics.** Kaggle rank, course certificates,
  follower count. Ask: does this lead to an interp paper or a research
  role? If not, deprioritize.
- **Comparison to people in different situations.** A Stanford MS student
  with 4 NeurIPS papers is not your benchmark. Your benchmark is your
  trajectory six months ago.
- **Waiting to "be ready."** Don't wait to write a paper, start a blog,
  email a researcher. Readiness comes from doing, not preparing to do.

---

## Part 9 — Concrete first-week actions

If you're going to do anything in the next seven days, do these:

1. Read Anthropic's "A Mathematical Framework for Transformer Circuits"
   first pass (figures + abstract + intro).
2. Skim Neel Nanda's interp tutorial index, pick chapter 1, set aside time
   to work through it.
3. Install TransformerLens in a fresh notebook, load GPT-2 small, print
   one attention pattern. Just to break the seal.
4. Add one paper-review file to `writing/paper-reviews/` — even rough.
5. Start a `learning/exercises/2026-05-induction-heads.ipynb` and commit
   the empty file. The folder exists once it has content.

These are deliberately small. The point is to start the cadence.

---

## Part 10 — When this doc is wrong

Re-read this every six months. The strategy above will be wrong in places
because:
- The interp field will have moved (e.g., a new paradigm replaces SAEs;
  a new program replaces MATS).
- You'll learn things that change your read of your own situation.
- Your interest will sharpen — "mech interp broadly" will collapse into a
  more specific sub-area (circuits, SAEs, behavioural interp,
  representations). Let it.

When you revise, leave the old version in git history. The trail of how
your thinking evolved is itself useful — and honest about the path.

---

*Last revised: 2026-05-07 (rewrite to anchor on mechanistic interpretability).
Next review: 2026-11.*
