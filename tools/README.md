# Tools

Reusable code and templates that span projects.

| Folder | Use for |
| --- | --- |
| [`snippets/`](snippets/) | Bits of code you keep reaching for — plotting helpers, eval functions, data loaders. |
| [`templates/`](templates/) | Notebook templates, slide templates, report templates. |

If a snippet stabilizes and is used in 2+ projects, consider promoting it to
its own pip-installable package and depending on it from each project's
`pyproject.toml`.
