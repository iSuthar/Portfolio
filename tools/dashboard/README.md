# Dashboard

Generates [`dashboard.html`](../../dashboard.html) at the repo root —
a single-page summary of the portfolio: highlights, timeline, commit
activity, status board.

## Run

From the repo root:

```bash
make dashboard
```

or directly:

```bash
python tools/dashboard/build.py
```

Output is a single self-contained HTML file (inline CSS + SVG, zero external
assets). Open it locally with `open dashboard.html` or serve via GitHub
Pages.

## What it reads

- **Projects** — every dated subfolder under `projects/` and `research/`.
  Pulls title from the H1, status from the `Status:` line, start date from
  the `YYYY-MM-` slug prefix.
- **Highlights** — re-renders the table from the root `README.md`.
- **Commits** — `git log --all` for the GitHub-style heatmap.
- **Counts** — paper reviews, blog posts, exercises.

Zero dependencies — Python stdlib only. The script is short enough to
fork and customise.
