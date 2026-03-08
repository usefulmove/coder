# Lessons

## uv tool install with flat-layout multi-module packages
When a project has multiple top-level modules (e.g. `main.py`, `chatbot.py`),
setuptools refuses to build without explicit module declarations. Fix:
add `[tool.setuptools] py-modules = [...]` to `pyproject.toml`.
