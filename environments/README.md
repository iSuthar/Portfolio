# Environments

Shared, reusable environments. The default is **per-project `pyproject.toml`
managed by uv** — most of the time you don't need anything here.

This folder is for environments that don't fit cleanly inside a single project:

- A heavy CUDA / PyTorch base you want to share across several research
  projects.
- A geospatial stack (GDAL, rasterio) that's easier to install via conda.
- A `Dockerfile` you reuse across deployments.

## Suggested layout

```
environments/
├── pytorch-cuda/
│   ├── environment.yml      # conda env
│   └── README.md            # how to use it
├── geospatial/
│   └── environment.yml
└── docker/
    └── ml-base.Dockerfile
```
