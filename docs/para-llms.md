# Docs for AIs

> llms.txt, Markdown for each section and how to give this knowledge to an AI

This documentation also comes as plain text, made for AIs. That way Claude, ChatGPT or any agent can learn how to set up and use Savanna and answer with the right menu names.

## Files

| File | What it has |
|---|---|
| [`/llms.txt`](https://oviniciusramosp.github.io/kite-download/llms.txt) | The index in the [llms.txt](https://llmstxt.org) format, with a link to the Markdown of each section, in English and Portuguese |
| [`/llms-full.txt`](https://oviniciusramosp.github.io/kite-download/llms-full.txt) | The whole documentation in English, in one file |
| [`/pt/llms-full.txt`](https://oviniciusramosp.github.io/kite-download/pt/llms-full.txt) | The whole documentation in Portuguese, in one file |
| `/docs/<section>.md` | Each section in Markdown, like [comecar.md](https://oviniciusramosp.github.io/kite-download/docs/comecar.md) |

In each section of this page, **Copy Markdown** copies its text, and **Copy All** at the top copies the whole documentation, ready to paste into a chat.

## Give It to Your AI

- **In a chat**: paste the `llms-full.txt` address and ask the AI to read it, or use **Copy All** and paste.
- **In a Claude project or a GPT**: download `llms-full.txt` and attach it as knowledge.
- **In Claude Code, Codex, Cursor and other MCP apps**: turn on the [MCP Server](https://oviniciusramosp.github.io/kite-download/docs/servidor-mcp.md). The `kite_help` tool reads these same articles straight from the installed app, in its version and offline.

## Inside the App

Savanna's AI panel already knows these articles. When a question is about Savanna, the articles that answer it go along with the question. See [About the Help Center](https://oviniciusramosp.github.io/kite-download/docs/central-de-ajuda.md).

## The kite_help Tool

Through the MCP Server, `kite_help` takes:

- no arguments, for the list of articles with id, title and summary
- `query`, for the article that best answers it, in full, and up to 4 more
- `article`, for one article by id
- `language` (`pt`, `en` or `es`), to change the language, which defaults to the app's
