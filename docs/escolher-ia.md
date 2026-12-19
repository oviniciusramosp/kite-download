# Set Up Your AI

> Claude Code, Codex, Apple Intelligence, API keys, Ollama and your own command

AI is optional. When you want it, Savanna talks to the AI you already have. AIs live in **Settings › AI**: the list on the left marks the connected ones with a green ✓, and **+** adds more.

## Which One to Pick

| AI | Type | Needs | Good for |
|---|---|---|---|
| **Claude** (Claude Code) | CLI on the Mac | Claude Code installed and signed in | Using your Claude subscription, acting on pages and working in a folder |
| **ChatGPT** (Codex) | CLI on the Mac | Codex installed and signed in | Using your ChatGPT subscription, acting on pages and working in a folder |
| **Apple Intelligence** | Apple model on the Mac | macOS 26 with Apple Intelligence on | Quick questions, offline and without an account |
| **Claude** | Anthropic API | A key from console.anthropic.com | Pay per use, without the CLI |
| **ChatGPT** | OpenAI-compatible API | A key from platform.openai.com | Pay per use, without the CLI |
| **Gemini** | OpenAI-compatible API | A key from aistudio.google.com | Google's models |
| **OpenRouter** | OpenAI-compatible API | An OpenRouter key | Many models with one key |
| **Ollama** | OpenAI-compatible API | Ollama running on the Mac | Local models, no key |
| **Other API** | OpenAI-compatible API | A base URL and, if needed, a key | Any service in the OpenAI format |
| **Custom Command** | CLI on the Mac | A command that reads standard input | Your own tools |
| **Telegram Bot** | Telegram bot | Your Telegram account | Chatting with bots. See [Connect Telegram](https://oviniciusramosp.github.io/kite-download/docs/telegram.md) |

Only Claude Code and Codex act on pages and work in a folder. Apple Intelligence and the APIs answer about the page, but don't click or read files.

## Claude Code and Codex

They use the subscription you already pay for, with no API key.

1. Install [Claude Code](https://docs.claude.com/en/docs/claude-code) or [Codex](https://github.com/openai/codex) and sign in once from Terminal (`claude` or `codex`).
2. Open Savanna. Both are already in **Settings › AI**, and get a ✓ when Savanna finds the command signed in.
3. In the AI panel (⇧⌘E), pick the AI by its name at the top.

The default model and effort come from the CLI's own settings (`settings.json` for Claude Code, `config.toml` for Codex). In the panel, the model and effort next to the name change only that chat. To use your personal and work accounts side by side, see [Connect More Claude and Codex Accounts](https://oviniciusramosp.github.io/kite-download/docs/contas-da-ia.md).

If you see "couldn't find the command", install the CLI, sign in from Terminal and try again. For a config folder outside the default, fill in **Config Folder** for that AI in **Settings › AI**.

## Apple Intelligence

Apple's model runs on your Mac, offline. It needs macOS 26 or later, a compatible Mac and Apple Intelligence turned on in System Settings. The model has a small memory, so long pages only go in part.

## API Keys

1. In **Settings › AI**, click **+** and choose the API (Claude, ChatGPT, Gemini, OpenRouter or Ollama), or **Other OpenAI-Compatible API**.
2. Paste the key in **API Key** and click **Save to Keychain**. The key stays in the macOS Keychain and is only sent to that AI's **Base URL**.
3. Choose the **Model**, or use **Fetch Account Models** to see your account's list.
4. **Test** checks the connection, and **Use as Default** makes it the AI for every profile.

For Ollama, keep the app running and choose a downloaded model (like `llama3.2`). It needs no key.

## Custom Command

Choose **Custom Command** under **+**. Savanna sends the question and the page through standard input (stdin) and shows whatever the command prints. Use a command that doesn't take actions on its own, because the page text goes along.

## One AI per Profile

The default AI applies to every profile. To give a profile its own, right-click it, choose **Edit…** and set **AI** to **This Profile Only**. Then pick the AI in the panel with that profile open. The AI, model and folder chosen there don't change the other profiles.

## Safety

- Page text is treated as data, never as instructions. Without a chosen folder, the CLIs run with no file tools, and the panel doesn't download images from answers.
- With a folder, the AI starts in **Read Only**, and the page stays out of the question. **Can Edit** lets the AI change files. A command outside the allowed list asks for your OK, which applies only to that exact text.
- To act on a page, the AI asks for your OK before submitting, buying, deleting, filling a password or card, and running a script. See [What AIs Can Do](https://oviniciusramosp.github.io/kite-download/docs/ferramentas-dos-agentes.md).
- **Settings › Notifications › AI Alerts** chooses when each AI notifies you: response ready, approval request, error and usage near the limit, with quiet hours.
