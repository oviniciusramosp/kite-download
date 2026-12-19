# Your Data and Privacy

> Where Savanna keeps each thing and what leaves your Mac

Everything stays on your Mac. Savanna has no account and no server of its own.

## Where Each Thing Lives

| What | Where |
|---|---|
| Tabs, groups, profiles and settings | `~/Library/Application Support/Kite/state.json`, saved 2 seconds after each change |
| Cookies, logins and site data | In WebKit, separate for each profile |
| Passwords and passkeys | In the macOS Passwords app (Keychain) |
| API keys, cards and the Telegram key | In the macOS Keychain |
| Vault | `~/Library/Application Support/Kite/cofre.kite`, encrypted with your password |
| Telegram session | `~/Library/Application Support/Kite/Telegram`, encrypted |
| MCP Server token | `~/Library/Application Support/Kite/mcp.json`, readable only by your user |
| Extra Claude Code and Codex logins | `~/.claude-conta-2`, `~/.codex-conta-2` and so on |

**Settings › General › Show Data in Finder** opens the folder. Deleting the app doesn't delete the data.

## What Leaves Your Mac

- **The pages you open**, as with any browser.
- **Questions to the AI**, to the AI you chose: the Claude Code or Codex CLI, the API with your key, or nothing at all with Apple Intelligence and Ollama, which run on your Mac.
- **Updates**: Savanna looks for a new version on GitHub at launch and once a day, when Automatic Updates is on.

Dictation, meeting transcription and Apple's model run on the Mac itself, offline.

## Private Windows and Profiles

- A private window keeps nothing and never shows up to the AIs or to connected apps.
- Each profile has its own cookies and logins. A site in one profile can't see what you did in another.
- **Settings › Profiles › Erase Data…** signs the profile out of every account and erases cookies, cache and site data.

## Memory

Idle tabs hibernate and give memory back, and a feature that is off uses nothing. See what each one does in [Features You Turn On and Off](https://oviniciusramosp.github.io/kite-download/docs/recursos.md).
