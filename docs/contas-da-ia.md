# Connect More Claude and Codex Accounts

> Use your personal and work accounts side by side in the AI panel

The AI panel uses the Claude Code and Codex already installed on your Mac, with each account's subscription. No API key needed. Each extra account lives in its own folder, with its own login, and shows up in the panel menu next to the others.

## Add an Account

1. Open the AI panel (⇧⌘E).
2. Click the AI name at the top of the panel.
3. Choose **Add Claude Account…** or **Add Codex Account…**
4. Terminal opens with the login. Sign in with the other account in the browser it opens.
5. When Terminal says it is done, close the window and go back to Savanna.

The new account appears in the menu as **Claude (your email)** or **Codex (your email)**. Savanna keeps its login in `~/.claude-conta-2` or `~/.codex-conta-2` (the number goes up with each new account).

## Switch Accounts in a Chat

- In the AI name menu, pick the account that should answer. The next question already goes through it.
- The circle with initials next to the name shows the account in use. Hover it to see the email and plan.
- Clicking the initials opens the login again for **that** account. Use it to sign in with a different email in place of the current one.

## One Account per Profile

Each profile can have its own AI. Right-click the profile in the sidebar, choose **Edit…** and set **AI** to **This Profile Only**, then pick the account in the panel with that profile open. Your work profile asks through the work account, and your personal one through yours.

## Accounts You Already Have

If you already use other Claude Code folders (like `~/.claude-work`) or Codex folders (like `~/.codex-work`), Savanna finds the ones that are signed in and adds them to the menu on its own.

To point to a folder by hand, go to **Settings › AI**, pick the AI and fill in **Config Folder**. Empty uses the default folder (`~/.claude` or `~/.codex`).

## Remove an Account

In **Settings › AI**, pick the account and click **−**. So it does not come back, also delete its folder (for example `~/.claude-conta-2`) in Finder. That signs out only that account.

## Good to Know

- The login of the Claude app for Mac is separate. Savanna does not read or change its account.
- The default model and effort of each account come from its own settings (Claude Code `settings.json`, Codex `config.toml`).
- A chat that continues in the same project folder only carries on with the same account. Switching accounts starts the CLI conversation from scratch, with the history shown on screen.
