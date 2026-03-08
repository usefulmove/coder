# coder PRD

## Problem

Developers need quick, high-quality code examples and an interactive coding assistant without leaving the terminal. Existing tools are either too heavyweight or require context-switching to a browser.

## Goals

- Provide a single-shot code example generator for any concept/language
- Provide a multi-turn conversational coding assistant
- Output is rendered cleanly in the terminal (markdown)
- Stay minimal — no unnecessary dependencies

## Scope

**In scope:**
- `main.py` — single-shot code example CLI (`coder` entrypoint)
- `chatbot.py` — multi-turn REPL assistant

**Out of scope:**
- Web UI
- File editing / agentic capabilities
- Authentication / user accounts
