# Features You Turn On and Off

> Each feature, what it does and what changes when it is off

Everything you can turn on and off in **Settings › Features**, in the order of the groups there. When off, a feature loads nothing and gives back the memory it used. Almost all of them start on.

## Memory

- **Memory Limit**: Measures Savanna every minute and hibernates idle tabs when it goes over the maximum memory. Off: Nothing is measured, and tabs hibernate only by idle time and by number of tabs.
- **Background Tabs**: A tab opened with ⌘ loads in the background. Off: A tab opened with ⌘ only loads when you go to it.
- **Misbehaving Tabs**: Flags tabs that are heavy or keep probing the Mac. Off: No tab is measured and no script goes into pages.
- **Trim YouTube Comments**: With YouTube above 800 MB, removes the comments you already scrolled past when you go back to the video, and the next ones keep loading. Off: Scrolled comments stay on the page until you leave the video. Needs **Misbehaving Tabs**.
- **Release Hidden YouTube Lists**: With YouTube above 800 MB, releases Home and the other lists hidden behind the video, and they come back whole when you return. Off: Home and the other lists stay whole in memory behind the video. Needs **Misbehaving Tabs**.
- **Page Memory Cleanup**: A tab above 800 MB makes WebKit collect JavaScript garbage and release the caches it rebuilds on its own, without reloading. Off: WebKit cleans up only when macOS asks for memory. Needs **Misbehaving Tabs**.

## Navigation

- **Site Icons**: Each site's icon on its tabs. Off: Tabs show a globe, no icons downloaded.
- **Ad Blocking**: Ads and trackers from other sites. Off: Rules leave memory and sites.
- **Bookmarks**: Folders with icon and color, for one profile or all. Off: No star or list, and your bookmarks stay on disk.
- **Bookmark Preview**: In Manage Bookmarks, a small picture of the chosen site, opened hidden and without the profile's data. Off: The preview column shows only the name and address, without opening the site. Needs **Bookmarks**.
- **History**: Records the pages you open, per profile, for the History card on the new tab. Private windows are left out. Off: Nothing new is recorded, and what was already recorded stays on disk.
- **Read Later**: Saves the page to a list in each profile and closes the tab, with videos apart to watch in a row. Off: No button or shortcut, and the list is kept for when you turn it back on. [Learn more](https://savannabrowser.com/docs/ler-depois.md)
- **Download Manager**: List with pause, history and a folder per profile. Off: Saves to Downloads and shows it in Finder, no list.
- **Unread Counter**: Number of new messages on the tab and folder, from the site's title and its notifications. Off: No number on tabs, and the title shows as the site wrote it.
- **Duplicate Tabs**: Badge on a tab opened again at the same address, which closes the older copy with one click. Off: No badge on tabs opened twice. Organize Tabs still closes the duplicates.
- **Site Notifications**: Site alerts in Notification Center while the tab is open. Off: Sites can't alert you, and no script goes into pages.
- **Dark Mode for Websites**: Darkens the sites chosen with the moon in the address, or all of them, whether the Mac is light or dark. Off: No moon and no script in pages, and the site list is kept.
- **Translate Pages**: A button in the address bar translates pages in other languages right on your Mac, with no AI and without sending the text anywhere, like in Safari. Off: No button and no script on pages, and translated pages go back to the original.
- **Markdown Reader**: .md files open formatted, with tables, tasks, code, math and diagrams. Off: .md files show as plain text.
- **Reader Mode**: Button in the address bar of pages with an article that shows just the text, without ads and menus, with theme, font and size. Off: No button, and no script looks for articles in pages.
- **Chrome Extensions**: Chrome extensions in the profiles you choose, with a toolbar button and per-site permissions. Off: No extension runs, and they stay installed for when you turn it back on. [Learn more](https://savannabrowser.com/docs/extensoes.md)
- **Handoff**: The front tab shows up on the iPhone and iPad on the same iCloud account to continue in Safari. Private windows are left out. Off: No tab shows up on your other devices, and what comes from Safari on the iPhone still opens here.
- **Live Text in Images**: Right-click an image and Select Text in Image lets you copy its text, look up what it shows and lift the subject, all analyzed on your Mac. Off: Gone from the image right-click menu, and nothing is analyzed.
- **Speed Test**: Measures internet download, upload and responsiveness with macOS networkQuality, with history. Off: Gone from the menu, and the history stays on disk.
- **What's New**: The highlights of each new version show up the first time Savanna opens. Off: Doesn't open by itself, and What's New stays in the Help menu.
- **Automatic Updates**: Looks for a new version at launch and once a day, downloads it on its own and swaps Savanna when it quits. Off: Nothing is checked on its own, and Check for Updates stays in the Savanna menu.

## AI

- **AI Panel**: Chat about the page and your folders. Off: No button, chat or AI checks. [Learn more](https://savannabrowser.com/docs/painel-de-ia.md)
- **Floating AI Button**: Button over the page that grows when the mouse gets close, to chat with the AI in bubbles without opening the panel. Off: No button over pages, and the AI panel stays in the top bar.
- **Voice Dictation**: Microphone in the AI panel, transcribed on this Mac. Off: No microphone in the AI panel.
- **AI Attachments**: Images, PDFs and files in your question, by dragging, pasting or choosing. Off: No paperclip in the panel, and what was in the field leaves memory.
- **Comment on Elements**: Numbered pins on page elements, each with your comment, sent to the AI at once. Off: No comment mode, and the pins leave the pages and the panel. [Learn more](https://savannabrowser.com/docs/painel-de-ia.md)
- **Developer Mode**: In comments, change the element's CSS like in Figma, and right-click shows the element tree to pick a child. Off: Comments go back to text only, and right-click opens the usual menu. Needs **Comment on Elements**. [Learn more](https://savannabrowser.com/docs/painel-de-ia.md)
- **AIs Use the Browser**: AIs read, click and fill in pages and organize your tabs, with your OK before sending, buying or deleting. Off: AIs don't click, fill in or touch your tabs.
- **AI Cursor**: An arrow in each AI's color glides to where it clicks, types and scrolls, with its name beside it. Off: AIs act without the arrow, only with the outline where they acted. Needs **AIs Use the Browser**.
- **Organize Tabs with AI**: The AI suggests folders for the profile's tabs, you preview them and apply with one click. Off: No organize button or menu, and the AI asks for OK in the simple dialog.
- **Organize Bookmarks with AI**: In Manage Bookmarks, the AI suggests folders and names, and Savanna finds duplicates and broken links, with a preview and Undo. Off: No Organize with AI button in Manage Bookmarks.
- **Help in AI**: The AI panel reads the Help Center when the question is about Savanna. Off: The AI answers without the articles, and the Help Center stays in the Help menu. [Learn more](https://savannabrowser.com/docs/central-de-ajuda.md)
- **AI Usage**: Logs the tokens of each panel reply, per profile. Off: Nothing is logged, and what was logged stays on disk.
- **Chats Outside Savanna**: The panel history shows Claude Code and Codex chats opened in Terminal, so you can continue them in Savanna. Off: The history shows only Savanna chats, and the CLI folders are not read.
- **Telegram**: Your Telegram account in Savanna, to chat with bots in the AI panel. Off: TDLib doesn't load, and the login is kept for when you turn it back on. Starts off. [Learn more](https://savannabrowser.com/docs/telegram.md)

## Privacy and Passwords

- **Private Windows**: A window that keeps nothing, with ⇧⌘N. Off: No ⇧⌘N, and open windows close. [Learn more](https://savannabrowser.com/docs/janelas-privadas.md)
- **Touch ID for Private Windows**: Covers private windows when your Mac locks or Savanna stays in the background for 1 min. Off: Private windows stay visible until you close them. Needs **Private Windows**. [Learn more](https://savannabrowser.com/docs/janelas-privadas.md)
- **Vault**: Private window that keeps its tabs and logins encrypted, opened only with a password. Off: Leaves the menu, and what is stored stays on disk, locked. [Learn more](https://savannabrowser.com/docs/cofre.md)
- **Passwords and Passkeys**: Saved passwords right below login fields. Off: No suggestion in fields and no script on login pages.
- **Smart Fields**: Recognizes password, email, phone and card fields by their label, so AutoFill and the keyboard get them right. Off: Fields stay as the site made them, and no script goes into pages.
- **My Info in Forms**: Name, email, phone and address from your Contacts card right below fields that Smart Fields recognizes. Off: No suggestions in forms, and Contacts aren't read.
- **Cards**: Cards saved in the Keychain, filled with Touch ID in card fields. Off: No suggestions in card fields, and cards stay in the Keychain.
- **Camera and Microphone**: Only sites you allow open the camera and see your device list. Off: macOS asks for each site, and every site sees the device list.
- **Links Without Tracking**: Removes tracking markers like utm, fbclid and gclid from the address before the page opens, like in Safari. Off: Addresses open as they came, with the tracking markers.
- **Tracker Blocking**: Stops known trackers from the EasyPrivacy list on every site, like Safari's Tracking Prevention. Off: The list leaves memory and sites, and trackers load again.
- **Privacy Report**: How many trackers blocking stopped on each site in the last 7 days, in the lock menu, in a modal and in a new tab card, like in Safari. Off: Nothing is counted, and what was already counted stays on disk.

## Video and Sound

- **Picture in Picture**: Button in the bar, on the tab and in the corner of the video to pop it out into a floating window. Off: No button and no script in pages, and video only pops out through the site itself.
- **Automatic Picture in Picture**: The playing video moves to a floating window when you switch tabs or minimize, and comes back when you return. Off: The video only floats when you use the button. Needs **Picture in Picture**.
- **Music Player**: Pill in the top bar with the music playing in your tabs, opening into cover art and controls. Off: No pill and no script in pages.
- **Music and Spotify in the Player**: The player also shows and controls the Music and Spotify apps on your Mac. Off: The player shows only the music in your tabs, and Savanna does not listen to the apps.
- **Per-Tab Volume**: Speaker on the tab playing sound, with volume and mute just for it. Off: No speaker on tabs, and pages go back to their own volume.
- **Sound Badge**: Sound badge on the icon of a tab playing audio or video, and on the profile dot when the tab is in another profile. Off: No badge on icons or profiles.
- **Icons That Follow the Sound**: Tab and player sound icons rise and fall with what plays, measured inside the page. Where the site does not allow measuring, the wave moves on its own while it plays. Off: Sound icons stay still, and pages stop measuring the sound.
- **Page Media**: The tab's images, videos and audio in a grid, to copy the address or download with the profile's session. Off: Gone from the menu and the tabs, and no script looks for media.
- **Download Media**: Button on Hotmart, Circle, Upward and Altra course pages, and on YouTube, X and Instagram, with Download Video on hover, to download the videos with yt-dlp. Off: No button on courses or when hovering videos, and what was downloading stays paused. Needs **Download Manager**. [Learn more](https://savannabrowser.com/docs/cursos.md)
- **Transcription**: The sound of a tab or meeting turns into text on your Mac, with no internet. Off: Gone from the tab menu, and nothing listens to Savanna's sound.

## Meetings and Calendar

- **Floating Meeting**: Google Meet moves to a window above everything when you leave the tab. Off: The meeting stays in the tab when you leave it.
- **Meet Notes**: Captions, chat and your notes from Google Meet calls, saved as Markdown when you leave. Off: No script runs on Meet and nothing from calls is kept. [Learn more](https://savannabrowser.com/docs/notas-do-meet.md)
- **In-Person Notes**: Speak or type anytime with ⌥⌘N, and the AI returns a Markdown note to copy, save or share. Off: No button or shortcut, and the unsaved note goes to the notes folder. [Learn more](https://savannabrowser.com/docs/notas-presenciais.md)
- **Calendar**: Events from every account in the Mac's Calendar app in a top bar panel, read only. Off: No button or shortcut, and Savanna doesn't read Calendar. [Learn more](https://savannabrowser.com/docs/agenda.md)
- **Next Event**: On Google Calendar and Meet tabs, how long until the next Calendar event, from 30 minutes out. Off: No badge on tabs, and Savanna doesn't read Calendar.
- **Check Your Look**: Your camera image in a panel on the top bar, with camera and microphone switching and the microphone level, to check before a meeting. Off: The top bar button goes away, and the camera and microphone it opened turn off.

## Productivity

- **Tasks**: A task list in each profile, with tabs saved as tasks and tasks the AI pulls from the page. Off: No button or shortcut, and your tasks are kept for when you turn it back on. [Learn more](https://savannabrowser.com/docs/tarefas.md)
- **Tasks in Reminders**: Each profile's tasks live in a Reminders list, both ways, and show up on your iPhone through iCloud. Off: Tasks stay only in Savanna, and the lists remain in Reminders. Starts off. Needs **Tasks**. [Learn more](https://savannabrowser.com/docs/tarefas.md)
- **Reminders**: Remind Me of This Tab creates a reminder in the Reminders app, which rings on your Mac and iPhone and reopens the page in the right profile. Off: No Remind Me of This Tab, and the reminders you created stay in the Reminders app. [Learn more](https://savannabrowser.com/docs/lembretes.md)
- **Personal Dashboard**: Tasks, reminders, calendar, AI usage, downloads, notes and history widgets on the new tab, read only while it is on screen. Off: The new tab goes back to just the address field. [Learn more](https://savannabrowser.com/docs/painel-pessoal.md)
- **Siri and Shortcuts**: Ask Siri or build in the Shortcuts app: open sites, switch profile, read and summarize the page and the meeting notes. Off: The actions stay in the Shortcuts app, but Savanna turns the requests down.

## For Developers

- **Inspect Element**: Developer tools on right-click. Off: Removed from the page right-click menu.
- **Site Tools**: Your CSS and scripts on chosen sites. Off: No script or CSS enters pages.
- **MCP Server**: Claude Code, Codex and other Mac apps use the tabs of every profile through kite-mcp. Off: No outside app can reach Savanna, and the socket stays closed. Starts off. [Learn more](https://savannabrowser.com/docs/servidor-mcp.md)
