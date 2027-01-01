# Gmail in Your Hero

**Your Hero brings the mail of your Gmail account into `hmail`. You read it there, answer it there, and both sides stay the same.**

> **Status: partly ready.** All of it is tested with answers of Google that are kept in the tests. It was not used with a real Gmail account yet. Try it first with an account that is not important.

## What You Can Do

| You do in `hmail` | What happens in Gmail |
|---|---|
| Read a mail | It is read there too |
| Give it a star, or take it away | The same |
| Archive it, or put it in Spam or Trash | The same |
| Give it a label that came from Gmail | The same |
| Write to a mail address, or answer a mail | Gmail sends it, and it is in Sent there |

What you do in Gmail shows in `hmail` at the next look. Your Hero looks once a minute.

## What Is Pulled In

- **The first time:** the newest 1000 mails. Older mails stay only in Gmail.
- **After that:** everything that is new, and every change of a label, a star or a place.
- **Of each mail:** who wrote it, who got it, the subject, the time, the text, the labels, and the names of the files.
- Your own labels of Gmail become labels in `hmail`. A label with the same name is the same label.

Drafts and chats of Gmail are not pulled in.

## What Is Sent

Only what you do yourself. A mail waits 5 seconds, so you can still undo it. Then Gmail sends it, in the name of your account.

A mail is never sent twice. When the line breaks at the wrong moment, `hmail` says that it is not sure. Then look in Sent in Gmail before you send it again.
