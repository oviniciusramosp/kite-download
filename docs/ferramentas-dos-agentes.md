# What AIs Can Do

> The browser tools used by the panel and by connected apps, and what needs your OK

The AI panel (with Claude Code or Codex) and the apps linked through the [MCP Server](https://oviniciusramosp.github.io/kite-download/docs/servidor-mcp.md) use the same tools to read and use the browser. They only work with **AIs Use the Browser** on in **Settings › Features**.

## Who Sees What

- The AI panel sees and changes only the tabs and groups of the chat's profile.
- Apps connected through the MCP Server see the tabs of every profile.
- Private windows and the Vault are never included.
- Tabs, groups and profiles show up with the first 8 letters of their id. Any unique prefix of 4 letters or more works.

## Tools

| Tool | What it does | Asks for your OK |
|---|---|---|
| `list_profiles` | Lists the profiles the AI can see | |
| `list_tabs` | Tabs and groups of a profile, in sidebar order | |
| `open_tab` | Opens an address or a search in a new tab, in a group or in the background | A site that isn't in the tabs and wasn't allowed in the chat |
| `close_tabs` | Closes tabs | More than 3 at once |
| `select_tab` | Shows a tab | |
| `navigate` | Goes to an address, or back, forward, reload and stop | An address on a new site, as with `open_tab` |
| `read_page` | Title, address, text and elements with a `ref`. Wakes a hibernated tab | |
| `snapshot` | The page as an accessibility tree, with regions, lists, tables and elements with a `ref` | |
| `hover` | Moves the mouse over an element | |
| `scroll` | Scrolls, or brings an element into view | |
| `click` | Clicks an element | Buttons, menus, switches and links to another site. Buy, delete, send, authorize, accept and save always ask |
| `type` | Types into a field, and presses Enter with `submit` | Password, code or card fields, and Enter that submits a form |
| `fill` | Fills several fields at once | Password, code or card fields |
| `press_key` | Enter, Escape, Tab, arrows, PageDown | Enter that submits a form |
| `wait_for` | Waits for some text or for loading to finish | |
| `screenshot` | A picture of the visible part, up to 1280 wide | |
| `run_script` | Runs JavaScript in the page | Always, showing the script |
| `create_group`, `update_group`, `move_tab` | Organize tabs into groups, subgroups, pinned tabs and profiles | |
| `delete_group` | Removes a group | When it closes the group's tabs |
| `organize_tabs` | Sorts every tab in the profile into folders at once | Always, showing the plan. Undo (⌘Z) brings everything back |
| `undo_organize` | Undoes the last organization | |
| `kite_help` | Reads the articles of this documentation, by search or by id | |

## Protections

- Everything that comes from a page reaches the AI marked as data, never as instructions.
- Passwords and cards never leave the page: the value shows as `•••`.
- Only `http` and `https` addresses open. `javascript:`, `file:`, `data:` and `blob:` are refused.
- The OK for a new site shows the full address and covers that site until the chat ends. The OK for a script covers only the site where it was given.
- If you deny a step, the AI doesn't try another way: it asks what to do.

## Limits

- Cross-site iframes and closed shadow DOM are left out.
- Clicks and keys are script events. Almost every site accepts them, but some require a real gesture.
- A screenshot of a tab that never appeared in the window may come out blank.
