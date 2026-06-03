# Updating this portfolio on GitHub

Two flows: **one-time setup** to get the repo online, then **the loop you
repeat every time you change something**.

## First time only — get it on GitHub

Authenticate `gh` once if you haven't:

```bash
gh auth login
```

Then from inside `Portfolio/`:

```bash
git commit -m "Initial scaffold of data science portfolio"
gh repo create Portfolio --public --source=. --remote=origin --push
```

That command does three things at once: creates the GitHub repo, links it to
your local one as `origin`, and pushes `main`. Use `--private` instead of
`--public` if you'd rather keep it hidden until it's polished.

## Every time after — the 3-line loop

Whenever you've changed anything (added a notebook, edited a README, finished
a project):

```bash
git add -A
git commit -m "<short message — what changed and why>"
git push
```

That's it. GitHub now matches your local copy.

## Good habits inside that loop

- **Commit small, commit often.** One commit per logical change beats one
  giant "lots of stuff" commit. `git log` becomes your project journal.
- **Write the message for future-you.** `"Add EDA notebook for flight
  delay"` is good. `"updates"` is useless.
- **Notebooks strip cleanly automatically.** `nbstripout` is registered as a
  git filter, so committed notebooks have no cell outputs. Don't worry
  about it. (After a fresh clone on a new machine, re-register with
  `uv tool install nbstripout && nbstripout --install`.)
- **Check before you push** if you're unsure: `git status` shows what's
  staged, `git diff --cached` shows what's actually in those changes.

## When you mess something up

| Problem | Fix |
| --- | --- |
| Wrong commit message, not pushed yet | `git commit --amend -m "new message"` |
| Forgot a file in the last commit, not pushed yet | `git add <file> && git commit --amend --no-edit` |
| Committed but want to undo (keep changes) | `git reset --soft HEAD~1` |
| Accidentally committed a big data file | Stop. Fixing history after a push is doable but needs care — ask before doing anything destructive. |

## Optional but worth setting up later

- **Branches for big work.**
  ```bash
  git checkout -b new-project-X
  # do work, commit
  git push -u origin new-project-X
  gh pr create
  ```
  Overkill for solo small edits, but a habit worth building before you
  collaborate with anyone.
- **Tags for milestones.** When something is "done" or you cut a yearly
  snapshot:
  ```bash
  git tag -a v2026 -m "End-of-year snapshot"
  git push --tags
  ```
- **GitHub Pages.** Once you want a public website, the existing structure
  (every folder has a README) plays well with `mkdocs` or `quarto`.
  Configure when you're ready, not now.

## A typical day

```bash
# morning: pull anything you pushed from another machine
git pull

# do work — edit notebooks, write code, update READMEs

# end of session
git add -A
git status                          # eyeball it
git commit -m "Add MFCC feature extraction to speech-emotion"
git push
```

That's the whole story.
