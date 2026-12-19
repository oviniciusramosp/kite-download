# Chrome Extensions

> Install Chrome extensions and choose the profiles and sites where they run

Savanna runs extensions made for Chrome with the same engine as Safari extensions. It needs macOS 15.4 or later.

## Add

- **From the Chrome Web Store**: open the extension's page in Savanna and click **Add to Savanna** inside the address bar. You can also paste the link in **Settings › Extensions**.
- **From a file or folder**: in **Settings › Extensions**, click **Add Folder or .crx File** and choose the extension's folder (with its `manifest.json`), a `.crx` or a `.zip`.

Before it goes in, Savanna shows what the extension will be able to do. Nothing is installed until you click **Add**. If it uses something only Chrome has, that Savanna doesn't adapt yet, the warning shows up there.

## Toolbar Button

Every extension turned on in the profile gets a button in the top bar, with its icon and the number it shows. Clicking opens its popup. With a right click:

- **Allow** or **Block** on the current tab's site.
- **Read and Change All Sites**: when off, it only runs on the sites you allow.
- **Open Side Panel**, when it has one.
- **Extension Options**, when it has them.

## What Only Chrome Has

Some extensions use parts that only exist in Chrome. Savanna adapts the most common ones:

- **Side panel**: opens to the right of the page, like Meet Notes. If the extension asks for it, clicking its button opens and closes the panel.
- **Hidden page** (`offscreen`): runs outside the window for as long as the extension needs it.
- **Mac apps** (native messaging): Savanna finds the app registered for Chrome, Chromium, Brave, Edge or Savanna itself (in `~/Library/Application Support/Kite/NativeMessagingHosts`), and only opens it for the extensions the app accepts.

## Profiles and Data

In **Settings › Extensions**, each extension's more options button chooses the profiles where it runs. Each profile keeps its data separately, like its session. Private windows don't run extensions.

**Update from Folder** reads the folder the extension came from again, handy when you are building one. **Remove** deletes the extension and its data in every profile.

## Memory

With no extension turned on in a profile, nothing from extensions is in memory. Each extension turned on costs the same as in Safari: its background page and its scripts in the pages. To turn everything off, go to **Settings › Features** and turn off **Chrome Extensions**. They stay installed.
