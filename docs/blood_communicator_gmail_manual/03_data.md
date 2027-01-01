# Data, Keys and Limits

## What Is Pulled In

- **The first time:** the newest 1000 mails. Older mails stay only in Gmail.
- **After that:** everything that is new, and every change of a label, a star or a place.
- **Of each mail:** who wrote it, who got it, the subject, the time, the text, the labels, and the names of the files.
- Your own labels of Gmail become labels in `hmail`. A label with the same name is the same label.

Drafts and chats of Gmail are not pulled in.

## What Is Sent

Only what you do yourself. A mail waits 5 seconds, so you can still undo it. Then Gmail sends it, in the name of your account.

A mail is never sent twice. When the line breaks at the wrong moment, `hmail` says that it is not sure. Then look in Sent in Gmail before you send it again.

## Where It Is Kept

| What | Where |
|---|---|
| The mails | In the database of `hcommunicator` on your Hero, as all your other mail. From there they also go to the Foundry repository of your Hero |
| The key of an account | In the secrets of `hero_router`, encrypted. Its name begins with `HERO_COMMUNICATOR_GMAIL_` |
| The client of Google | In the same secrets, as `GOOGLE_CLIENT_SECRET_JSON` |
| The files of a mail | Only in Gmail. Your Hero keeps their names |

The key is never in the database, in a log, or in an answer to a window. Your Hero never sees your Google password.

Your Hero talks straight to Google. No other server is between them. Other Heroes do not get these mails.

Only you can use these methods, and who is an administrator of your Hero. Another Hero cannot.

## When `erase` Is Used

The mails go out of the database. Foundry keeps the history of what was in a repository. So old versions can still be there.

## What Does Not Work Yet

| What | How it is now |
|---|---|
| Files | `hmail` shows the names and cannot open them. A program can get a file with the method `account_file`. A mail that you send has no files |
| Text | Plain text only. A mail in HTML is shown as text. Text above 256 KiB is cut |
| Mails older than the newest 1000 | They are not pulled in |
| A window to connect | Only the command in the terminal |
| More than one account that may send | A new mail goes out from the first one. An answer goes out from the account that got the mail |
| Drafts | Those of Gmail do not come here, and those of `hmail` do not go there |
| Delete for ever | Only on your Hero. In Gmail the mail stays in Trash |
| A new label | A label that you make in `hmail` is made in Gmail when you first use it on a Gmail mail |
