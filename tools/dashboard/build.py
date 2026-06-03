#!/usr/bin/env python3
"""Generate dashboard.html from the portfolio folder structure.

Walks the portfolio, parses git history, and renders a single self-contained
HTML page (inline CSS + SVG, no external assets) summarising the journey.

Run from the repo root:
    make dashboard
or directly:
    python tools/dashboard/build.py
"""
from __future__ import annotations

import re
import subprocess
import sys
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta
from html import escape
from pathlib import Path

if sys.version_info >= (3, 11):
    import tomllib
else:
    tomllib = None  # type: ignore

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "dashboard.html"

STATUS_COLOURS = {
    "done": "#16a34a",
    "experiments": "#2563eb",
    "modeling": "#7c3aed",
    "exploration": "#d97706",
    "write-up": "#0891b2",
    "proposal": "#64748b",
    "writing": "#0891b2",
    "submitted": "#ea580c",
    "published": "#059669",
}


# ---------- data extraction ----------

def list_dated_projects(folder: Path) -> list[dict]:
    items = []
    if not folder.is_dir():
        return items
    for p in sorted(folder.iterdir()):
        if not p.is_dir() or p.name.startswith(("_", ".")):
            continue
        readme = p / "README.md"
        text = readme.read_text() if readme.exists() else ""
        items.append(
            {
                "slug": p.name,
                "path": str(p.relative_to(ROOT)),
                "title": _first_h1(text) or p.name,
                "status": _parse_status(text),
                "start": _date_from_slug(p.name) or _date_from_readme(text),
                "kind": folder.name,
            }
        )
    return items


def _first_h1(text: str) -> str | None:
    m = re.search(r"^#\s+(.+)$", text, re.MULTILINE)
    return m.group(1).strip() if m else None


def _parse_status(text: str) -> str:
    m = re.search(r"\*\*Status:\*\*\s*`([^`]+)`", text)
    if m:
        return m.group(1).strip()
    m = re.search(r"Status:\s*`([^`]+)`", text)
    return m.group(1).strip() if m else "unknown"


def _date_from_slug(slug: str) -> date | None:
    m = re.match(r"(\d{4})-(\d{2})-", slug)
    if m:
        return date(int(m.group(1)), int(m.group(2)), 1)
    return None


_MONTHS = {m: i + 1 for i, m in enumerate(
    ["January", "February", "March", "April", "May", "June",
     "July", "August", "September", "October", "November", "December"]
)}


def _date_from_readme(text: str) -> date | None:
    """Look for `**Started:** <Month YYYY>` or `**Dates:** <Month YYYY>` lines."""
    m = re.search(r"\*\*(?:Started|Dates|Date):\*\*\s*([A-Z][a-z]+)\s+(\d{4})", text)
    if m and m.group(1) in _MONTHS:
        return date(int(m.group(2)), _MONTHS[m.group(1)], 1)
    return None


def git_commits_per_day() -> dict[date, int]:
    try:
        out = subprocess.check_output(
            ["git", "-C", str(ROOT), "log", "--all", "--pretty=format:%ad", "--date=short"],
            text=True,
            stderr=subprocess.DEVNULL,
        ).strip()
    except subprocess.CalledProcessError:
        return {}
    if not out:
        return {}
    counts: Counter[date] = Counter()
    for line in out.splitlines():
        try:
            counts[datetime.strptime(line, "%Y-%m-%d").date()] += 1
        except ValueError:
            continue
    return dict(counts)


def count_files(folder: Path, pattern: str = "*.md", exclude_readme: bool = True) -> int:
    if not folder.is_dir():
        return 0
    n = 0
    for p in folder.glob(pattern):
        if exclude_readme and p.name == "README.md":
            continue
        n += 1
    return n


def parse_highlights() -> str:
    readme = (ROOT / "README.md").read_text()
    m = re.search(r"## Highlights\s*\n(.+?)(?=\n## )", readme, re.DOTALL)
    if not m:
        return ""
    table_md = m.group(1).strip()
    rows = [ln for ln in table_md.splitlines() if ln.strip() and not re.match(r"^\|\s*-", ln)]
    if not rows:
        return ""
    html = ['<table class="highlights"><thead>']
    for i, line in enumerate(rows):
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        cells = [_md_inline(c) for c in cells]
        tag = "th" if i == 0 else "td"
        html.append("<tr>" + "".join(f"<{tag}>{c}</{tag}>" for c in cells) + "</tr>")
        if i == 0:
            html.append("</thead><tbody>")
    html.append("</tbody></table>")
    return "".join(html)


def _md_inline(s: str) -> str:
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"_(.+?)_", r"<em>\1</em>", s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', s)
    return s


# ---------- cadence pulse ----------

def days_since(d: date | None, today: date) -> int | None:
    return (today - d).days if d else None


def latest_file_date(folder: Path, pattern: str = "*.md", exclude_readme: bool = True) -> date | None:
    if not folder.is_dir():
        return None
    latest = None
    for p in folder.glob(pattern):
        if exclude_readme and p.name == "README.md":
            continue
        # try filename date YYYY-MM-DD-... or YYYY-MM-...
        m = re.match(r"(\d{4})-(\d{2})(?:-(\d{2}))?", p.name)
        if m:
            y, mo = int(m.group(1)), int(m.group(2))
            d_ = int(m.group(3)) if m.group(3) else 1
            try:
                d_obj = date(y, mo, d_)
            except ValueError:
                d_obj = date.fromtimestamp(p.stat().st_mtime)
        else:
            d_obj = date.fromtimestamp(p.stat().st_mtime)
        if latest is None or d_obj > latest:
            latest = d_obj
    return latest


def commit_streak(commits: dict[date, int], today: date) -> int:
    if not commits:
        return 0
    streak = 0
    d = today
    # allow today OR yesterday as the streak anchor (catch up to UTC drift)
    if d not in commits and (d - timedelta(days=1)) in commits:
        d = d - timedelta(days=1)
    while d in commits:
        streak += 1
        d -= timedelta(days=1)
    return streak


# ---------- tool stack ----------

def collect_dependencies() -> dict[str, list[str]]:
    """Return {library: [project_slug, ...]} from every project pyproject.toml."""
    usage: dict[str, list[str]] = defaultdict(list)
    for kind in ("projects", "research"):
        folder = ROOT / kind
        if not folder.is_dir():
            continue
        for p in sorted(folder.iterdir()):
            if not p.is_dir() or p.name.startswith(("_", ".")):
                continue
            pp = p / "pyproject.toml"
            if not pp.exists():
                continue
            try:
                if tomllib is not None:
                    data = tomllib.loads(pp.read_text())
                    deps = data.get("project", {}).get("dependencies", [])
                else:
                    deps = []
                    in_block = False
                    for line in pp.read_text().splitlines():
                        if "dependencies = [" in line:
                            in_block = True
                            continue
                        if in_block:
                            if "]" in line:
                                in_block = False
                                continue
                            m = re.search(r'"([^">=<\[\]\s]+)', line)
                            if m:
                                deps.append(m.group(1))
            except Exception:
                deps = []
            for raw in deps:
                # normalise: strip version pins, extras
                lib = re.split(r"[\[<>=!~ ]", raw)[0].strip().lower()
                if lib:
                    usage[lib].append(p.name)
    return dict(usage)


# ---------- reading & writing velocity ----------

def velocity_per_month(folders_and_patterns: list[tuple[Path, str]], months_back: int = 12,
                       today: date | None = None) -> list[tuple[str, int]]:
    today = today or date.today()
    counts: Counter[tuple[int, int]] = Counter()
    for folder, pattern in folders_and_patterns:
        if not folder.is_dir():
            continue
        for p in folder.glob(pattern):
            if p.name == "README.md":
                continue
            m = re.match(r"(\d{4})-(\d{2})", p.name)
            if m:
                y, mo = int(m.group(1)), int(m.group(2))
            else:
                d_ = date.fromtimestamp(p.stat().st_mtime)
                y, mo = d_.year, d_.month
            counts[(y, mo)] += 1
    # last `months_back` months ending at this month
    out = []
    cur = date(today.year, today.month, 1)
    for _ in range(months_back):
        out.append((cur.strftime("%b %y"), counts.get((cur.year, cur.month), 0)))
        if cur.month == 1:
            cur = date(cur.year - 1, 12, 1)
        else:
            cur = date(cur.year, cur.month - 1, 1)
    out.reverse()
    return out


# ---------- milestones (parsed from about/journey.md) ----------

def current_quarter_milestones() -> tuple[str, list[str]]:
    """Return (heading, bullets) for the milestone block covering today."""
    journey = ROOT / "about/journey.md"
    if not journey.exists():
        return "", []
    text = journey.read_text()
    # Find all `**Months X-Y (...)`** blocks and their bullets
    blocks = re.findall(
        r"\*\*Months\s+(\d+)\s*[-–]\s*(\d+)[^*]*\*\*\s*(.+?)(?=\n\*\*Months|\n\*\*Beyond|\n---|\Z)",
        text,
        re.DOTALL,
    )
    if not blocks:
        return "", []
    # Heuristic: pick the first block (Months 0-6) for now — user manually advances
    # by editing the doc. Future enhancement: track relative to a reference date.
    start_m, end_m, body = blocks[0]
    heading = f"Months {start_m}–{end_m}"
    bullets = []
    for line in body.splitlines():
        m = re.match(r"\s*-\s+(.+?)\s*$", line)
        if m:
            bullets.append(m.group(1))
    return heading, bullets


# ---------- chart rendering ----------

def render_timeline(items: list[dict], today: date) -> str:
    items = [i for i in items if i["start"]]
    if not items:
        return '<p class="muted">No dated projects yet.</p>'
    items.sort(key=lambda x: x["start"])
    earliest = items[0]["start"]
    span_days = max(30, (today - earliest).days + 30)

    label_w = 280
    chart_w = 600
    width = label_w + chart_w + 20
    bar_h = 22
    row_gap = 10
    height = len(items) * (bar_h + row_gap) + 40

    parts = [f'<svg viewBox="0 0 {width} {height}" class="timeline" role="img">']

    # month gridlines
    cur = date(earliest.year, earliest.month, 1)
    while cur <= today:
        x = label_w + (cur - earliest).days / span_days * chart_w
        parts.append(f'<line x1="{x:.1f}" y1="20" x2="{x:.1f}" y2="{height-10}" class="grid"/>')
        if cur.month == 1:
            parts.append(f'<text x="{x:.1f}" y="14" class="grid-label">{cur.year}</text>')
        # advance month
        if cur.month == 12:
            cur = date(cur.year + 1, 1, 1)
        else:
            cur = date(cur.year, cur.month + 1, 1)

    # today marker
    today_x = label_w + (today - earliest).days / span_days * chart_w
    parts.append(
        f'<line x1="{today_x:.1f}" y1="20" x2="{today_x:.1f}" y2="{height-10}" class="today-line"/>'
    )

    for i, p in enumerate(items):
        y = i * (bar_h + row_gap) + 20
        x_start = label_w + (p["start"] - earliest).days / span_days * chart_w
        # done projects: assume ~1.5 months span; in-progress: extend to today
        end = today if p["status"] != "done" else p["start"] + timedelta(days=45)
        end = min(end, today)
        x_end = label_w + (end - earliest).days / span_days * chart_w
        bar_w = max(8, x_end - x_start)
        colour = STATUS_COLOURS.get(p["status"], "#6b7280")
        title = escape(p["title"])
        parts.append(
            f'<a href="{escape(p["path"])}/" target="_blank">'
            f'<text x="{label_w-10}" y="{y+15}" class="row-label" text-anchor="end">{title[:46]}</text>'
            f'<rect x="{x_start:.1f}" y="{y}" width="{bar_w:.1f}" height="{bar_h}" fill="{colour}" rx="3"/>'
            f'<text x="{x_start+8:.1f}" y="{y+15}" class="bar-label">{escape(p["status"])}</text>'
            f"</a>"
        )

    parts.append("</svg>")
    return "".join(parts)


def render_cadence_pulse(commits: dict[date, int], today: date) -> str:
    last_commit = max(commits) if commits else None
    last_review = latest_file_date(ROOT / "writing/paper-reviews")
    last_blog = latest_file_date(ROOT / "writing/blog")
    streak = commit_streak(commits, today)

    def cell(label: str, days: int | None, warn_after: int = 30) -> str:
        if days is None:
            value, klass = "—", "muted"
        else:
            value = "today" if days == 0 else f"{days}d"
            klass = "warn" if days > warn_after else ""
        return (
            f'<div class="pulse-cell {klass}">'
            f'<div class="pulse-num">{value}</div>'
            f'<div class="pulse-label">{label}</div></div>'
        )

    return (
        '<div class="pulse">'
        + cell("since last commit", days_since(last_commit, today), 7)
        + cell("since last paper review", days_since(last_review, today), 14)
        + cell("since last blog post", days_since(last_blog, today), 90)
        + f'<div class="pulse-cell"><div class="pulse-num">{streak}</div>'
        f'<div class="pulse-label">commit streak</div></div>'
        + "</div>"
    )


def render_tool_stack(usage: dict[str, list[str]]) -> str:
    if not usage:
        return '<p class="muted">No project pyproject.toml files yet.</p>'
    rows = sorted(usage.items(), key=lambda kv: (-len(kv[1]), kv[0]))[:14]
    max_count = max(len(v) for _, v in rows)
    parts = ['<div class="bars">']
    for lib, projects in rows:
        n = len(projects)
        pct = int(n / max_count * 100)
        parts.append(
            f'<div class="bar-row">'
            f'<div class="bar-label-text">{escape(lib)}</div>'
            f'<div class="bar-track"><div class="bar-fill" style="width:{pct}%"></div></div>'
            f'<div class="bar-count">{n}</div>'
            f"</div>"
        )
    parts.append("</div>")
    return "".join(parts)


def render_velocity(months: list[tuple[str, int]]) -> str:
    if not months:
        return '<p class="muted">Nothing to plot yet.</p>'
    max_v = max((c for _, c in months), default=0)
    width = 720
    h = 140
    pad_l = 30
    pad_b = 24
    chart_w = width - pad_l - 10
    chart_h = h - pad_b - 10
    n = len(months)
    bar_w = chart_w / n * 0.7
    gap = chart_w / n * 0.3

    parts = [f'<svg viewBox="0 0 {width} {h}" class="velocity" role="img">']
    # baseline
    parts.append(
        f'<line x1="{pad_l}" y1="{10+chart_h}" x2="{pad_l+chart_w}" '
        f'y2="{10+chart_h}" class="grid"/>'
    )
    # y-axis label
    if max_v > 0:
        parts.append(f'<text x="{pad_l-6}" y="14" class="axis-label" text-anchor="end">{max_v}</text>')
    parts.append(f'<text x="{pad_l-6}" y="{10+chart_h+3}" class="axis-label" text-anchor="end">0</text>')

    for i, (label, count) in enumerate(months):
        x = pad_l + i * (bar_w + gap) + gap / 2
        bar_h = (count / max_v * chart_h) if max_v else 0
        y = 10 + chart_h - bar_h
        colour = "#2563eb" if count > 0 else "#e5e7eb"
        parts.append(
            f'<rect x="{x:.1f}" y="{y:.1f}" width="{bar_w:.1f}" '
            f'height="{bar_h:.1f}" fill="{colour}" rx="2">'
            f'<title>{escape(label)}: {count}</title></rect>'
        )
        # x-axis label (every other month if cramped)
        if n <= 12 or i % 2 == 0:
            parts.append(
                f'<text x="{x + bar_w/2:.1f}" y="{h-6}" class="axis-label" '
                f'text-anchor="middle">{escape(label)}</text>'
            )
    parts.append("</svg>")
    return "".join(parts)


def render_milestones(heading: str, bullets: list[str]) -> str:
    if not bullets:
        return '<p class="muted">No milestones parsed from <code>about/journey.md</code>.</p>'
    items = "".join(f"<li>{_md_inline(b)}</li>" for b in bullets)
    return (
        f'<div class="milestones-block">'
        f'<div class="milestones-heading">Current focus: {escape(heading)}</div>'
        f'<ul class="milestones-list">{items}</ul>'
        f'<div class="milestones-foot">From '
        f'<a href="about/journey.md">about/journey.md</a> — edit the doc to revise.</div>'
        f"</div>"
    )


def render_commit_heatmap(commits: dict[date, int], today: date) -> str:
    if not commits:
        return (
            '<p class="muted">No commits yet — once you commit, this will fill in '
            "GitHub-style.</p>"
        )

    end = today
    start = end - timedelta(days=52 * 7)
    # snap start to Sunday (weekday Sunday = 6)
    while start.weekday() != 6:
        start -= timedelta(days=1)

    cell = 12
    gap = 3
    weeks = (end - start).days // 7 + 1
    width = weeks * (cell + gap) + 30
    height = 7 * (cell + gap) + 25

    max_count = max(commits.values())
    shades = ["#ebedf0", "#9be9a8", "#40c463", "#30a14e", "#216e39"]

    parts = [f'<svg viewBox="0 0 {width} {height}" class="heatmap" role="img">']

    # day labels
    for dow_label, dow in [("Mon", 1), ("Wed", 3), ("Fri", 5)]:
        # in our grid Sunday = row 0
        row = (dow - 6) % 7
        y = row * (cell + gap) + cell - 2
        parts.append(f'<text x="0" y="{y}" class="dow-label">{dow_label}</text>')

    d = start
    last_month_label = None
    for w in range(weeks):
        for dow_idx in range(7):
            if d > end:
                break
            count = commits.get(d, 0)
            if count == 0:
                colour = shades[0]
            else:
                idx = min(4, 1 + int((count - 1) / max(1, max_count - 1) * 3))
                colour = shades[idx]
            x = 25 + w * (cell + gap)
            y = dow_idx * (cell + gap)
            tip = f"{d.isoformat()}: {count} commit{'s' if count != 1 else ''}"
            parts.append(
                f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" fill="{colour}" rx="2">'
                f"<title>{tip}</title></rect>"
            )
            # month label on first week of each month
            if d.day <= 7 and (last_month_label != d.month):
                parts.append(
                    f'<text x="{x}" y="{7*(cell+gap)+15}" class="month-label">'
                    f"{d.strftime('%b')}</text>"
                )
                last_month_label = d.month
            d += timedelta(days=1)
    parts.append("</svg>")

    # legend
    legend = ['<div class="legend"><span>Less</span>']
    for s in shades:
        legend.append(f'<span class="legend-cell" style="background:{s}"></span>')
    legend.append("<span>More</span></div>")
    return "".join(parts) + "".join(legend)


# ---------- HTML assembly ----------

CSS = """
:root { color-scheme: light dark; }
* { box-sizing: border-box; }
body {
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;
  margin: 0; padding: 32px 24px; max-width: 1100px; margin: 0 auto;
  background: #fafafa; color: #1f2937; line-height: 1.5;
}
h1 { margin: 0 0 4px; font-size: 28px; font-weight: 700; }
h2 { margin: 32px 0 12px; font-size: 16px; font-weight: 600;
     text-transform: uppercase; letter-spacing: 0.05em; color: #4b5563; }
.subtitle { color: #6b7280; font-size: 14px; margin-bottom: 24px; }
.muted { color: #9ca3af; font-style: italic; }
a { color: #2563eb; text-decoration: none; }
a:hover { text-decoration: underline; }
code { background: #f3f4f6; padding: 1px 6px; border-radius: 3px; font-size: 0.9em; }
.stats { display: grid; grid-template-columns: repeat(auto-fit, minmax(140px, 1fr));
         gap: 12px; margin-bottom: 8px; }
.stat { background: #fff; border: 1px solid #e5e7eb; border-radius: 8px; padding: 16px; }
.stat-num { font-size: 28px; font-weight: 700; color: #111827; }
.stat-label { font-size: 12px; color: #6b7280; text-transform: uppercase;
              letter-spacing: 0.05em; margin-top: 4px; }
.card { background: #fff; border: 1px solid #e5e7eb; border-radius: 8px;
        padding: 20px; margin-bottom: 8px; overflow-x: auto; }
table.highlights { width: 100%; border-collapse: collapse; }
table.highlights th, table.highlights td {
  padding: 10px 12px; text-align: left; border-bottom: 1px solid #e5e7eb;
  vertical-align: top; font-size: 14px;
}
table.highlights th { font-size: 12px; text-transform: uppercase; color: #6b7280;
                       letter-spacing: 0.05em; font-weight: 600; }
.timeline text.row-label { fill: #1f2937; font-size: 12px; }
.timeline text.bar-label { fill: #fff; font-size: 11px; font-weight: 500; }
.timeline text.grid-label { fill: #9ca3af; font-size: 10px; }
.timeline .grid { stroke: #e5e7eb; stroke-width: 1; stroke-dasharray: 2 2; }
.timeline .today-line { stroke: #ef4444; stroke-width: 1.5; stroke-dasharray: 4 2; }
.heatmap text { fill: #6b7280; font-size: 9px; }
.legend { display: flex; gap: 4px; align-items: center; font-size: 12px;
          color: #6b7280; margin-top: 8px; }
.legend-cell { display: inline-block; width: 12px; height: 12px; border-radius: 2px; }
.status-board { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
                gap: 12px; }
.status-list { background: #fff; border: 1px solid #e5e7eb; border-radius: 8px;
               padding: 16px; }
.status-list h3 { margin: 0 0 8px; font-size: 13px; text-transform: uppercase;
                  letter-spacing: 0.05em; color: #6b7280; font-weight: 600; }
.status-list ul { list-style: none; padding: 0; margin: 0; }
.status-list li { padding: 6px 0; font-size: 14px; border-bottom: 1px solid #f3f4f6; }
.status-list li:last-child { border-bottom: none; }
.pill { display: inline-block; padding: 1px 8px; border-radius: 999px; font-size: 11px;
        color: #fff; margin-left: 8px; }
.pulse { display: grid; grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));
         gap: 12px; margin-bottom: 8px; }
.pulse-cell { background: #fff; border: 1px solid #e5e7eb; border-radius: 8px;
              padding: 14px 16px; }
.pulse-num { font-size: 24px; font-weight: 700; color: #111827; }
.pulse-label { font-size: 11px; color: #6b7280; text-transform: uppercase;
               letter-spacing: 0.05em; margin-top: 2px; }
.pulse-cell.warn .pulse-num { color: #dc2626; }
.pulse-cell.muted .pulse-num { color: #9ca3af; font-weight: 500; }
.bars { display: flex; flex-direction: column; gap: 6px; }
.bar-row { display: grid; grid-template-columns: 140px 1fr 32px;
           align-items: center; gap: 10px; font-size: 13px; }
.bar-label-text { color: #1f2937; font-family: ui-monospace, SFMono-Regular, Menlo, monospace; }
.bar-track { background: #f3f4f6; border-radius: 4px; height: 16px; overflow: hidden; }
.bar-fill { background: #2563eb; height: 100%; border-radius: 4px; }
.bar-count { color: #6b7280; text-align: right; font-variant-numeric: tabular-nums; }
.velocity text.axis-label { fill: #9ca3af; font-size: 10px; }
.velocity .grid { stroke: #e5e7eb; stroke-width: 1; }
.milestones-block { padding: 4px 0; }
.milestones-heading { font-size: 13px; text-transform: uppercase; letter-spacing: 0.05em;
                       color: #2563eb; font-weight: 600; margin-bottom: 8px; }
.milestones-list { list-style: none; padding: 0; margin: 0 0 10px; }
.milestones-list li { padding: 8px 0 8px 22px; border-bottom: 1px solid #f3f4f6;
                       position: relative; font-size: 14px; }
.milestones-list li::before { content: "○"; position: absolute; left: 4px; top: 8px;
                               color: #9ca3af; font-size: 12px; }
.milestones-list li:last-child { border-bottom: none; }
.milestones-foot { color: #9ca3af; font-size: 12px; }
footer { margin-top: 40px; padding-top: 16px; border-top: 1px solid #e5e7eb;
         color: #9ca3af; font-size: 12px; }
@media (prefers-color-scheme: dark) {
  body { background: #0d1117; color: #c9d1d9; }
  h2 { color: #8b949e; }
  .subtitle, .muted, .stat-label, .legend, footer { color: #8b949e; }
  .stat, .card, .status-list, .pulse-cell { background: #161b22; border-color: #30363d; }
  .stat-num, .pulse-num { color: #f0f6fc; }
  table.highlights th, table.highlights td { border-color: #30363d; }
  table.highlights th { color: #8b949e; }
  code { background: #161b22; color: #c9d1d9; }
  a { color: #58a6ff; }
  .timeline text.row-label { fill: #c9d1d9; }
  .timeline text.grid-label { fill: #6e7681; }
  .timeline .grid { stroke: #30363d; }
  .status-list h3 { color: #8b949e; }
  .status-list li, .milestones-list li { border-color: #21262d; }
  .bar-label-text { color: #c9d1d9; }
  .bar-track { background: #21262d; }
  .velocity .grid { stroke: #30363d; }
  .milestones-heading { color: #58a6ff; }
}
"""


def build() -> str:
    today = date.today()
    projects = list_dated_projects(ROOT / "projects")
    research = list_dated_projects(ROOT / "research")
    all_items = projects + research
    commits = git_commits_per_day()

    n_papers = count_files(ROOT / "writing/paper-reviews")
    n_blog = count_files(ROOT / "writing/blog")
    n_exercises = count_files(ROOT / "learning/exercises", "*.ipynb", False) + count_files(
        ROOT / "learning/exercises", "*.py", False
    )
    n_commits = sum(commits.values())
    days_active = len(commits)

    in_progress = [p for p in all_items if p["status"] not in ("done", "published")]
    done = [p for p in all_items if p["status"] in ("done", "published")]

    tool_usage = collect_dependencies()
    velocity = velocity_per_month(
        [
            (ROOT / "writing/paper-reviews", "*.md"),
            (ROOT / "writing/blog", "*.md"),
        ]
    )
    milestone_heading, milestone_bullets = current_quarter_milestones()

    def status_list(title: str, rows: list[dict]) -> str:
        if not rows:
            inner = '<li class="muted">Nothing here yet.</li>'
        else:
            lis = []
            for r in rows:
                colour = STATUS_COLOURS.get(r["status"], "#6b7280")
                lis.append(
                    f'<li><a href="{escape(r["path"])}/">{escape(r["title"])}</a>'
                    f'<span class="pill" style="background:{colour}">{escape(r["status"])}</span></li>'
                )
            inner = "".join(lis)
        return f'<div class="status-list"><h3>{title}</h3><ul>{inner}</ul></div>'

    html = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Ankit Kumar — Portfolio Dashboard</title>
<style>{CSS}</style>
</head><body>

<h1>Ankit Kumar — Data Science Portfolio</h1>
<p class="subtitle">A working record of the journey. Last regenerated
<strong>{today.isoformat()}</strong>.</p>

<div class="stats">
  <div class="stat"><div class="stat-num">{len(projects)}</div>
       <div class="stat-label">Projects</div></div>
  <div class="stat"><div class="stat-num">{len(research)}</div>
       <div class="stat-label">Research</div></div>
  <div class="stat"><div class="stat-num">{n_papers}</div>
       <div class="stat-label">Paper reviews</div></div>
  <div class="stat"><div class="stat-num">{n_blog}</div>
       <div class="stat-label">Blog posts</div></div>
  <div class="stat"><div class="stat-num">{n_exercises}</div>
       <div class="stat-label">Exercises</div></div>
  <div class="stat"><div class="stat-num">{n_commits}</div>
       <div class="stat-label">Commits</div></div>
</div>

<h2>Cadence pulse</h2>
{render_cadence_pulse(commits, today)}

<h2>Highlights</h2>
<div class="card">{parse_highlights() or '<p class="muted">No highlights yet.</p>'}</div>

<h2>Timeline</h2>
<div class="card">{render_timeline(all_items, today)}</div>

<h2>Tool stack (libraries × projects)</h2>
<div class="card">{render_tool_stack(tool_usage)}</div>

<h2>Commit activity (last 52 weeks)</h2>
<div class="card">{render_commit_heatmap(commits, today)}</div>

<h2>Reading &amp; writing velocity (last 12 months)</h2>
<div class="card">{render_velocity(velocity)}</div>

<h2>What to focus on next</h2>
<div class="card">{render_milestones(milestone_heading, milestone_bullets)}</div>

<h2>Status board</h2>
<div class="status-board">
  {status_list("In progress", in_progress)}
  {status_list("Done", done)}
</div>

<footer>
  Regenerated by <code>make dashboard</code>
  (<a href="tools/dashboard/build.py">build.py</a>).
  See <a href="MAINTAINING.md">MAINTAINING.md</a> for how to keep this honest.
</footer>

</body></html>
"""
    return html


def main() -> None:
    OUT.write_text(build())
    print(f"wrote {OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
