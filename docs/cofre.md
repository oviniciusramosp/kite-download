# Vault

> A private window that keeps its tabs and logins, opened only with a password

The Vault is a private window that doesn't vanish when you close it. Its tabs and logins are stored encrypted on your Mac and only come back with your password.

## Open the Vault

1. Choose **File › Open Vault…** or press ⌥⇧⌘N.
2. The first time, create a password. After that, type the password and click **Open**.

Tabs show up as you left them, and the sites you signed in to keep you signed in.

## Lock

Click the lock in the sidebar, choose **File › Lock Vault** (⌃⌘L) or close the window. The Vault also locks by itself when the Mac sleeps, the screen locks or someone else switches into the Mac.

When it locks, Savanna saves the tabs and cookies, closes the pages and erases the session from memory.

## Change the Password

With the Vault open, click the three dots in the sidebar and choose **Change Password…**. You'll be asked for the current password again.

## Decoy Password

A second password that opens another, separate vault to show in place of the real one. With the Vault open, click the three dots in the sidebar and choose **Decoy Password…**.

Then lock it and open it with the decoy password to leave whatever tabs you want there. Both vaults live in the same file, which is always the same size, and the screen looks the same in both, menu included. On screen, there's no way to tell which password is the real one.

In the real vault, the same menu changes or removes the decoy password. Removing it erases the decoy vault and its tabs. The Vault doesn't use Touch ID, which would give away which password is the real one.

## If You Forget the Password

There's no way to recover it. On the password screen, **Erase Vault…** deletes everything stored so you can start a new one.

## What Is Kept

- The address and title of each tab, and which one was open.
- Site cookies, which keep you signed in.

Other site data, like local storage, lasts only while the Vault is open, so some sites ask you to sign in again. The Vault keeps no history, icons or downloads, and nothing in it goes to the AI.

The file lives at `~/Library/Application Support/Kite/cofre.kite`, encrypted with AES-GCM and a key derived from the password.
