# coder Architecture

## Overview

Two independent CLI tools backed by the Anthropic API, rendered via `rich`.

## Components

| Component | File | Responsibility |
|-----------|------|----------------|
| Code example generator | `main.py` | Single-shot: takes a concept + language, returns a concise code example with explanation |
| Conversational assistant | `chatbot.py` | Multi-turn REPL; maintains message history for the session |

## Runtime

- Python 3.13+
- Package manager: `uv`
- Entrypoint: `coder` (mapped to `main:main` in `pyproject.toml`)

## Key Decisions

| Decision | Rationale |
|----------|-----------|
| `claude-haiku-4-5` for single-shot | Fast, cheap for one-off lookups |
| `claude-sonnet-4-6` for chatbot | Better reasoning for multi-turn conversation |
| `rich` for output | Clean markdown rendering in terminal without a web UI |
| No system prompt in chatbot | Minimal; persona set via first assistant message |

## Known Issues

- `message.content[0].text` access in both files is not type-safe; content blocks can be non-text types
- `chatbot.py` passes `list[dict]` where `Iterable[MessageParam]` is expected (type mismatch)
