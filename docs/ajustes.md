# Every Setting

> Each Settings tab and what it changes

Open Settings with **⌘,** or from **Savanna Browser › Settings…**. The tabs are on the left. Some only show up with their feature on, like **Extensions** and **Telegram**.

## General

- **Search**: the **Search Engine** (Google, DuckDuckGo, Kagi, Bing or Perplexity), the **URL template** for your own engine, where `%s` becomes the term, and the **New tab page**.
- **Language**: English, Portuguese, Spanish or the Mac's. Applies when the app opens again.
- **App Icon**: the icon shown in the Dock.
- **Appearance**: **Minimal Mode** turns the sidebar, the profile dots and highlights gray, without the profile color.
- **Bookmarks**: whether a new bookmark outside a folder belongs to **This Profile Only** or to **All Profiles**.
- **Updates**: **Update Automatically**, the installed version and **Check for Updates**.
- **System**: make Savanna the default browser, and **Show Data in Finder**.

## Features

The list of everything you can turn on and off, in groups, with search. A feature that is off loads nothing and gives back the memory it used. The **?** next to some of them opens their article. The full list, with what each one does and what changes when it is off, is in [Features You Turn On and Off](https://oviniciusramosp.github.io/kite-download/docs/recursos.md).

Some features have their own settings right below:

- **Memory**: Savanna's **Maximum Memory** (6 GB by default), **Hibernate Idle Tabs** (20 minutes by default), **Tabs Loaded at Once**, **Keep Pinned Tabs Always Active**, the **Protected Sites** that never hibernate (Meet, Zoom and Teams by default), the memory in use right now and **Free Up Memory**.
- **Dark Mode for Websites**: the list of sites, or **All Websites** with exceptions.
- **Read Later**: how long read pages stay in Completed (**Keep Completed**, 7 days by default).
- **Meet Notes**: **Start Automatically in Every Meeting**, **Capture with the Panel Closed** and the notes folder of each profile.
- **In-Person Notes**: the folder where **Save** writes notes.
- **Automatic Picture in Picture**, **Unread Counter** and **Floating AI Button**: the sites where they stay off.
- **MCP Server**: the connected apps, **Connect** for each app found, **Copy Configuration** and **New Token**. See [Use Savanna in Other AI Apps](https://oviniciusramosp.github.io/kite-download/docs/servidor-mcp.md).

## Profiles

The list of profiles, with **Add Profile…**, **Edit…**, **Erase Data…** and the trash button. In **Edit…**:

- **General**: name, avatar (a symbol, an emoji or a photo) and color.
- **Session and Logins**: the profile's own session, or the same as another profile.
- **Sharing**: whether pinned tabs apply to every profile, whether blocking uses the shared rules, and whether the AI is the shared one or **This Profile Only**.
- **Main Account Email** and **Other Emails**: the emails suggested in login fields for that profile.
- The sites allowed or blocked for camera, microphone and notifications in that profile.

## Notifications

- **Site Notifications**: the sites that may notify you, per profile. They notify while the tab is open, and so the tab doesn't hibernate.
- **AI Alerts**: for each AI, when it notifies you (**Response Ready**, **Approval Request**, **Error** and **Usage Near the Limit**) and the **Quiet Hours**.

## Passwords

- **Passwords**: **Suggest in Login Fields** shows passwords saved in macOS right below login fields. **Open Passwords** opens the Mac's Passwords app.
- **Passkeys**: access to your passkeys and **Use the Savanna Bridge**, which asks macOS for the passkey directly once Apple grants the app permission.
- **Cards**: cards kept in the Keychain, filled with Touch ID in card fields. The number, name and expiry stay only in Savanna's Keychain.

## Tools

Your own CSS and JavaScript rules that run on the sites you choose, with no extension. Each rule has its sites, when the JavaScript runs and **Isolated mode**, which enables `kite.ask("question")` to open the AI with the page as context. **Apply and Reload** tests it right away.

## Blocking

- **Block ads and trackers**, with the WebKit blocker, the same as Safari.
- **Blocked domains**, one per line, on top of the built-in list.
- **Sites where blocking is off**.
- **Advanced rules**, a list in WebKit's `WKContentRuleList` format, applied with **Apply Rules**.

Blocking for a site can also be switched from the address lock.

## AI

The connected AIs, with **+** to add and **−** to remove. Each one shows its type, model, key (for APIs), **Config Folder** (for Claude Code and Codex), **Test** and **Use as Default**. See [Set Up Your AI](https://oviniciusramosp.github.io/kite-download/docs/escolher-ia.md).

## Extensions

The installed Chrome extensions, the profiles where each one runs and its permissions per site. See [Chrome Extensions](https://oviniciusramosp.github.io/kite-download/docs/extensoes.md).

## Telegram

The app key on Telegram, the sign-in to your account and the bots that show up in the AI panel. See [Connect Telegram](https://oviniciusramosp.github.io/kite-download/docs/telegram.md).
