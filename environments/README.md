# Environments

Shared, reusable environments. The default is **per-project `pyproject.toml`
managed by uv** — most of the time you don't need anything here.

This folder is for environments that don't fit cleanly inside a single project:

- A heavy CUDA / PyTorch base you want to share across several research
  projects.
- A geospatial stack (GDAL, rasterio) that's easier to install via conda.
- A `Dockerfile` you reuse across deployments.

For a single shared Python environment across the whole portfolio, use
[`portfolio/`](portfolio/). It is a non-packaged `uv` project meant for
notebooks, quick scripts, and cross-cutting utilities.

## Suggested layout

```
environments/
├── portfolio/
│   ├── pyproject.toml       # shared uv environment for the whole repo
│   └── README.md            # how to use it
├── pytorch-cuda/
│   ├── environment.yml      # conda env
│   └── README.md            # how to use it
├── geospatial/
│   └── environment.yml
└── docker/
    └── ml-base.Dockerfile
```
