# Connect Telegram

> Sign in with your Telegram account to chat with bots in the AI panel

Savanna talks to Telegram through TDLib, the official library of the Telegram apps. You sign in once with your account, and Savanna chats with bots the way you do in the app. A bot token doesn't work for this: with it, Savanna would take the messages away from the program that answers for the bot today.

## Turn On Telegram

1. Open Settings › Features and turn on **Telegram**. The **Telegram** tab shows up in Settings.
2. If TDLib isn't on your Mac, click **Install with Homebrew**. Terminal opens with `brew install tdlib`. When it finishes, close the window and go back to Savanna.

## Create the App Key

Telegram asks every app to have its own key, tied to your account.

1. Click **Create Key at my.telegram.org** and sign in with your phone.
2. Open **API development tools** and fill in the form (any app name and short name will do).
3. Copy the **api_id** and **api_hash** into the Telegram tab fields and click **Save Key**.

The key lives in the Mac Keychain, never in a file.

## Sign In

1. Type your phone with the country code, like `+1 555 123 4567`, and click **Sign In**.
2. The code arrives in the Telegram app (or by SMS). Type it and click **Confirm**.
3. If your account has a two-step password, Savanna asks for it too.

The session is encrypted in `~/Library/Application Support/Kite/Telegram`, with the key in the Keychain. **Sign Out** signs Savanna out of the account and deletes the session from the Mac.

## Chat with Bots

1. With the account connected, type each bot's @name under **Bots**, separated by spaces, like `@my_bot @other_bot`, and click **Add**. Any bot works, not only the ones you made in BotFather.
2. In the AI panel (⇧⌘E), pick the bot in the AI name menu, like any other AI.
3. Your question goes to the bot through your account, and the answer shows up in the same bubbles, with formatting, photos, files and the buttons the bot offers.

- **Use Page** starts off for bots. When on, the page title, address and text (or the selected part) go along, cut to fit one Telegram message.
- Link buttons open in a new tab. Action buttons notify the bot and show what it answers.
- Files are only downloaded when you click, and show up in Finder without opening.
- The bot keeps its own conversation: only the new question goes each time.

## What Savanna Sees

The signed-in account receives all your Telegram chats, like any Telegram app. Savanna only reads the chats with the bots you added, and the current page only goes to a bot when you send it.

## Memory

TDLib is heavy (tens of MB). It only opens when you sign in or chat with a bot, and closes by itself after 5 idle minutes. Turning the feature off closes it right away and keeps the session for when you turn it back on.
