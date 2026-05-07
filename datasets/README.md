# Datasets — Registry

This folder is **a registry of pointers**, not a place where data lives. Raw
data should be on disk somewhere outside the portfolio (an external drive,
S3, a cluster) — this folder just records *where*, *what licence*, and *how to
load it*.

## Conventions

- One markdown file per dataset: `<slug>.md`.
- Each file documents: source URL, licence, size, schema, where it's mounted
  on your machine(s), and the snippet to load it.

## Index

| Slug | Source | Licence | Where it lives |
| --- | --- | --- | --- |
| _none yet_ | | | |

## Example file

```markdown
# titanic

- **Source:** https://www.kaggle.com/c/titanic/data
- **Licence:** Kaggle competition rules
- **Size:** ~60 KB
- **Local path:** `~/data/titanic/`
- **Loader:** `pd.read_csv("~/data/titanic/train.csv")`
```
