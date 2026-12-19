# Use the AI Panel

> Ask about the page, attach files and let the AI read a folder

The AI panel sits next to the page and talks to Claude, Codex, Apple's model or an API you set up.

## Open and Ask

- **⇧⌘E** opens and closes the panel. **⇧⌘U** asks for a summary of the current page.
- With **Use Page** checked, the page text (and whatever is selected) goes with the question.
- Right-click part of a page and choose **Send to AI** to ask about just that part.
- Drag, paste or pick images, PDFs and files with the paperclip to attach them.
- Hold the microphone and speak to dictate the question. Transcription happens on your Mac. Text appears as you speak, and right-clicking the microphone picks the language.

## Comment on Page Elements

**⇧⌘K** (or the pin in the panel field) turns on comment mode. The element under the mouse is highlighted, and a click opens the comment field. Each comment becomes a numbered pin on the page itself.

- The pins show up in the panel, above the field. Click one to go to it on the page. Drag to change the order, or use the pencil and the X to change the text and remove it.
- With the mode on, clicking a pin on the page opens its comment again.
- **esc** or **Done** leaves the mode. The pins stay on the page.
- When you send, each pin goes with your comment, the element selector, its text, part of its HTML and a picture of it. Then the pins stay outlined on the page, to compare with the answer, until you click **Clear**.
- With a folder chosen, the pins go with only the comment and the selector, without the page content.

### Developer Mode

With **Developer Mode** on (Settings › Features), the comment becomes a design tool:

- The **</>** button in the comment field opens the element's **Style**, like in Figma: size, padding, margin, text, background, border, shadow and opacity, with color swatches, steppers, a slider and common values in dropdowns. Each change shows on the page right away. The arrow keys raise and lower numbers (by 10 with ⇧). Once open, it stays open for the next comments until you close it.
- The adjustments go with the comment, as before and after for each property, so the AI can bring them to the code. **Undo Adjustments**, **Clear** or removing the pin puts the element back as it was.
- **Right-click** shows the **Element Tree** at that point: the parents on top and the element under the pointer at the bottom, with the arrow to open the children. Hovering a row highlights the element on the page, and a click picks it to comment, even a small icon.

## Suggestions for Each Site

In a new chat, the panel suggests prompts that fit the open site, like **Summarize the Video** on YouTube, **Write a Reply** in Gmail or **Review the Code** on a GitHub pull request. Other sites get the general suggestions.

**Create Your Own…** saves a prompt of yours for the open site, and it shows up among that site's suggestions in the profile. Right-click one of your suggestions to edit or delete it.

## Pick the AI and the Model

The name at the top of the panel switches the AI. Next to it, the model and effort show what will answer, already with each account's default. For several accounts, see [Connect More Claude and Codex Accounts](https://oviniciusramosp.github.io/kite-download/docs/contas-da-ia.md).

## Work in a Folder

With Claude Code or Codex, **Choose Folder…** gives the AI a folder on your Mac.

- The AI starts as **Read Only**: it reads the files but changes nothing.
- With a folder, the page stays out of the question and the AI doesn't act on it, so a site's text can't steer what the AI reads on your Mac. Turning on **Use Page** removes the folder.
- **Can Edit** lets the AI change files in the folder.
- A command outside what is allowed asks for your OK in the panel, and the OK covers only that command.

## Saved Chats

The clock at the top opens the profile's chat history, with search. **New Chat** starts another one. An empty chat disappears when the panel closes.

**Outside Savanna**, in the same history, lists the Claude Code and Codex chats you opened in Terminal or your editor, from each connected account. Pick one to see its messages and continue where you left off, in the same folder and read only. It joins the profile's history only when you write in it. Turn it off in Settings › Features › Chats Outside Savanna.

## The AI Knows Savanna

When the question is about Savanna, like "how do I add another Claude account?", the AI gets the articles from this Help Center that answer it. You can turn this off in **Settings › Features › Help in AI**.
