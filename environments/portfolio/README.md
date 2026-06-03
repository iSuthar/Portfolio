# Portfolio uv Environment

Shared Python environment for the whole portfolio repo.

## Use it

```bash
cd /workspaces/Portfolio/environments/portfolio
uv sync
uv run jupyter lab
```

## What it is for

- Notebook work that spans multiple folders.
- Small scripts and helpers that are not tied to one project.
- A stable baseline stack without pulling in heavy project-specific deps.

## Included packages

- `jupyterlab`
- `ipykernel`
- `numpy`
- `pandas`
- `matplotlib`
- `seaborn`
- `scikit-learn`
- `plotly`
- `opencv-python-headless`
- `pillow`
- `tqdm`

Add more packages here only if they are truly shared across the whole repo.