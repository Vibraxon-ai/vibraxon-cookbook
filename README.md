# Vibraxon API Cookbook

Minimal, copy-ready starter examples for **[Vibraxon](https://vibraxon.ai/)** — a unified multi-model AI API gateway operated by **Vibraxon Limited** (Hong Kong).

[![Website](https://img.shields.io/badge/Website-vibraxon.ai-0052FF?style=flat-square)](https://vibraxon.ai/)
[![Model Catalog](https://img.shields.io/badge/Models-Catalog-0B1221?style=flat-square)](https://vibraxon.ai/model-catalog)
[![Docs](https://img.shields.io/badge/Docs-Quickstart-00A896?style=flat-square)](https://vibraxon.ai/docs/quickstart)
[![Calculator](https://img.shields.io/badge/Tool-Cost_Calculator-4F46E5?style=flat-square)](https://vibraxon.ai/tools/api-cost-calculator)

## Prerequisites

1. Obtain an API key from [vibraxon.ai](https://vibraxon.ai/) (or [request a workload quote](https://vibraxon.ai/contact?topic=sales#contact-form) for enterprise onboarding).
2. Copy `.env.example` to `.env` and fill in your server-side key. **Never commit `.env` or expose API keys in browser code.**
3. Run `curl/01-list-models.sh` first to inspect the exact model IDs enabled on your key.

## Examples Included

| File | Stack | What It Demonstrates |
| :--- | :--- | :--- |
| `curl/01-list-models.sh` | cURL | List live model IDs authorized for your API key (`GET /v1/models`) |
| `curl/02-chat-completions.sh` | cURL | Minimal OpenAI-compatible chat request (`POST /v1/chat/completions`) |
| `python/chat_openai_sdk.py` | Python | Using the official `openai` SDK with Vibraxon's Base URL |
| `python/seedance_video_task.py` | Python | Asynchronous video task submission & polling template |
| `node/chat_fetch.mjs` | Node.js 18+ | Zero-dependency native `fetch` chat completion request |

## Helpful Documentation

- **Model Catalog & Billing Units:** https://vibraxon.ai/model-catalog
- **Quickstart Guide:** https://vibraxon.ai/docs/quickstart
- **Claude Code Setup:** https://vibraxon.ai/docs/claude-guide
- **Codex CLI Setup:** https://vibraxon.ai/docs/codex-guide
- **Seedance Video Guide:** https://vibraxon.ai/docs/seedance-guide
- **Troubleshooting (401 / 404 / 429):** https://vibraxon.ai/docs/troubleshooting
- **Sales & Support:** sales@vibraxon.ai
