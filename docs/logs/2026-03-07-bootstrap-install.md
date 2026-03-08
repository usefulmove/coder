# Session: Bootstrap & Install
**Date:** 2026-03-07

## Overview
Bootstrapped the enso context structure for the `coder` project and installed
`coder` as a system-wide uv tool.

## Key Decisions
- Left `anthropic` and `rich` unpinned in dependencies
- Used `[tool.setuptools] py-modules` to resolve flat-layout multi-module build error

## Artifacts Modified
- `AGENTS.md` — added retrieval-led reasoning instruction; fixed §8.1/8.2 ordering
- `pyproject.toml` — added dependencies, setuptools py-modules config
- `docs/core/PRD.md` — created
- `docs/core/ARCHITECTURE.md` — created (includes known LSP issues)
- `docs/reference/LESSONS.md` — created (empty)
- `docs/` structure — bootstrapped

## Next Steps
- Fix type-unsafe `.content[0].text` access in `main.py` and `chatbot.py`
- Fix `MessageParam` type mismatch in `chatbot.py`
