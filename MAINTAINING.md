# Maintaining this portfolio

A practical guide to keeping the portfolio alive without it drifting into a
graveyard of half-finished folders. Read this once, then come back when
something feels off.

## The mental model

Three questions decide where any new thing goes:

1. **Is it a learning rep?** (course module, book exercise, kaggle entry,
   reimplementation) → [`learning/`](learning/).
2. **Is it a self-contained, end-to-end story?** (problem → data → method →
   result → write-up) → [`projects/`](projects/).
3. **Is it paper-shaped?** (long-lived, multi-experiment, has a manuscript) →
   [`research/`](research/).

Everything else: prose → [`writing/`](writing/), slides → [`talks/`](talks/),
reusable code → [`tools/`](tools/), dataset pointers →
[`datasets/`](datasets/).

If you're stuck deciding between `learning/` and `projects/`: default to
`learning/`. Things graduate up. They rarely graduate down.

## Starting new work

### A new project

```bash
cd /Users/ankitsuthar/Projects/Portfolio
cp -r projects/_template "projects/$(date +%Y-%m)-<slug>"
cd "projects/$(date +%Y-%m)-<slug>"
uv sync
```

Then update three things:
- `README.md` — replace placeholders with problem / data / method.
- `pyproject.toml` — set `name` and `description`.
- The first notebook (`notebooks/01_*.ipynb`).

Add a row to [`projects/README.md`](projects/README.md) so the index stays
current.

### A new research project

Same shape as a project, but:

```bash
cp -r research/_template "research/<slug>"
```

No date prefix — research is long-lived. Update
[`research/README.md`](research/README.md) and the **Highlights** table in
the root [`README.md`](README.md) once you have a result worth surfacing.

### A new learning entry

No template. Just create a folder under the right `learning/` subfolder with
a one-line `README.md` saying what it is. Keep it light — the point is reps,
not polish.

## The rules that matter

1. **Never commit raw data.** `data/raw/` is gitignored by design. If a file
   is small, public, and stable, an exception can live in `data/processed/`
   — but the default is "no."
2. **Never commit model artifacts.** `models/` is gitignored. Persist trained
   models to local disk or cloud storage; record *how* in the project README.
3. **Notebooks are exploration; `src/` is the truth.** When a function is
   used twice or stabilizes, move it from the notebook into `src/<area>/`,
   then `from src.X import Y` it back into the notebook. The Makefile
   targets (`make data`, `make features`, `make train`, `make eval`) only
   work if logic is in `src/`.
4. **Date-prefix every project.** `YYYY-MM-<slug>`. Sorts itself.
   Research and learning subfolders don't need dates.
5. **One notebook = one purpose.** If `02_features.ipynb` starts training a
   model, that work belongs in `04_modeling.ipynb`. Split rather than blur.
6. **Notebook outputs are stripped on commit.** `nbstripout` is registered as
   a git filter. After cloning fresh, run:
   ```bash
   uv tool install nbstripout
   nbstripout --install
   ```
7. **Update the index, not just the folder.** When a new project lands, edit
   `projects/README.md`. When the result is impressive, edit the root README
   **Highlights** table. An unindexed project doesn't exist for visitors.

## Cadence

| Cadence | Do |
| --- | --- |
| **Per work session** | Commit small. Write a 1-line note in the project's `README.md` if you learned something. |
| **End of a project** | Fill in the *Result* and *Limits* sections of the project README. Promote to **Highlights** in the root README if it's portfolio-worthy. |
| **Monthly** | Update [`about/cv.md`](about/cv.md). Skim [`learning/`](learning/) — anything that's been sitting >1 month with no progress should either be deleted or graduated. |
| **Quarterly** | Re-read root `README.md` as a stranger. Does it tell a coherent story? Are the **Highlights** still your best work? Prune. |
| **Yearly** | Tag a release (`git tag v2026`). Rewrite `about/bio.md` as if introducing yourself fresh. |

## Graduation paths

```
learning/         →  projects/         →  research/
(rough drills)       (showcase work)      (paper-shaped work)
```

- A `learning/kaggle/` entry that turned into a real end-to-end story →
  copy the artifacts into a fresh `projects/_template/` instance, leave a
  `_graduated.md` stub behind that points to the new home.
- A `projects/` entry that grew a manuscript and multiple experiments →
  move to `research/<slug>/` using `research/_template/`. Keep the original
  project folder, mark it `archived` in the README.

Never delete graduated work in place — the date trail matters.

## "Done" checklist for a project

Before marking a project `done` in its README and the index, it should have:

- [ ] A README that explains problem, data, method, result, and limits in
      under 2 minutes of reading.
- [ ] A reproducible path: `uv sync && make data && make train && make eval`
      runs end to end (or the README explains why not).
- [ ] At least one figure in `reports/figures/` worth showing.
- [ ] A row in `projects/README.md` (or `research/README.md`).
- [ ] A row in the root `README.md` **Highlights** table if it's among your
      best work.
- [ ] A dataset registry entry in `datasets/<slug>.md`.

## Common pitfalls

- **Folders that exist but are empty for >1 month.** Either fill them or
  delete them. Empty folders signal abandonment.
- **README that says "TODO."** Worse than no README — it's a public
  half-promise. Either write a real one-liner or delete the file.
- **Stale Highlights.** If your headline result is from 18 months ago,
  visitors assume you've stopped. Refresh quarterly.
- **Notebooks committed with outputs.** Should be impossible if `nbstripout`
  is installed — verify with `git diff --stat` on a notebook commit.
- **Data leaking into git.** Run `git ls-files | xargs -I{} du -k "{}" |
  sort -n | tail` periodically. Anything over a few hundred KB warrants a
  look.
- **The `about/cv.md` lying.** It's the easiest file to forget. Calendar
  reminder helps.

## When the structure stops fitting

This scaffold is built to scale, but it's not sacred. If you outgrow it —
say, you start doing serious applied research and `research/` needs its own
sub-tree by domain (`research/seismic/`, `research/nlp/`) — restructure
deliberately, in a single commit, with a note in the root README explaining
the change. Don't quietly let it drift.

The point of this portfolio is honesty about your trajectory. Keep it
honest.
