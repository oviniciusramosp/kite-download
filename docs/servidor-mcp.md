# Use Savanna in Other AI Apps

> Connect Claude Desktop, Cursor, VS Code, Claude Code and other apps to Savanna through the MCP Server

With the **MCP Server**, the AI apps on your Mac read and use Savanna's tabs: they summarize a page, organize tabs, fill in a form with your OK and read this Help.

## Turn It On

1. Open **Settings › Features** and turn on **MCP Server**.
2. Also turn on **AIs Use the Browser**, which lets AIs read and act on pages.

## Connect in One Click

The **MCP Server** section lists the apps found on your Mac, each with **Connect**:

- **Claude Code** and **Codex**, one row for each AI panel account.
- **Claude Desktop**, **Cursor**, **VS Code** (with Copilot) and **Windsurf**.

After connecting Claude Desktop, Cursor, VS Code or Windsurf, quit and reopen the app so it sees Savanna. Savanna only changes its own line in the app's configuration file and keeps a copy of the original file next to it.

**Update** appears when the app is linked to another copy of Savanna. **Disconnect** removes Savanna from the app.

## Other Apps

For an app that isn't listed and reads MCP servers from a JSON file, use **Copy Configuration** and paste it into that file.

## What to Ask

- "Summarize the tab I'm looking at in Savanna."
- "Organize my profile's tabs into folders by topic."
- "Fill in this form with the details from the email, but don't send it."
- "How do I turn on Meet Notes in Savanna?", which the AI answers by reading this Help.

## Security

Connected apps see the tabs of every profile, except private windows. Submitting a form, buying, deleting, filling in a password or card and running a script ask for your OK in Savanna. **New Token** disconnects every app, and they join again on their own with the new token.
