# Data, Keys and Limits

## What Is Pulled In

- **The first time:** the 30 chats where something was said last, with the last 50 messages of each.
- **After that:** everything that is new in these chats. A chat that was not here comes in when it is among your first 30.
- Chats with one person, groups, and large groups.
- The text of each message, who wrote it, when, and what it replies to.
- How far the others have read your messages.

Of a photo, a file, or a voice message only a word comes in, such as `[photo]` or `[file: plan.pdf]`.

Channels that only send news are left out. Secret chats are only on the phone where they began, so they are never here.

## What Is Sent

Only what you write, and how far you have read. A message has its own number. When the line breaks and your Hero sends it again, Telegram sees that number and shows the message once.

## Where It Is Kept

| What | Where |
|---|---|
| The messages | In the database of `hcommunicator` on your Hero, as all your other chats. From there they also go to the Foundry repository of your Hero |
| The key of an account | In the secrets of `hero_router`, encrypted. Its name begins with `HERO_COMMUNICATOR_TELEGRAM_` |
| The number of the program | In the same secrets, as `TELEGRAM_API_ID` and `TELEGRAM_API_HASH` |
| Photos, files and voice messages | Only at Telegram |

**Who has the key of an account is you, for Telegram.** So it is never in the database, in a log, or in an answer to a window. Your code and your password are not kept. The password itself is not sent to Telegram: only a proof that you know it.

Your Hero talks straight to the servers of Telegram. No other server is between them. Other Heroes do not get these chats.

Only you can use these methods, and who is an administrator of your Hero. Another Hero cannot.

## When `erase` Is Used

The messages go out of the database. Foundry keeps the history of what was in a repository. So old versions can still be there.

## What Does Not Work Yet

| What | How it is now |
|---|---|
| Photos, files, voice messages | Only a word says that they are there. You cannot send one |
| Changed and deleted messages | A message that is changed or deleted in Telegram stays here as it was. In `hchat` you cannot change or delete one that you sent |
| Begin a new chat | Write the first message in Telegram. Then the chat comes in |
| Reactions, polls, "is typing" | They are not shown |
| Long messages | At most 4096 bytes for each message |
| Signing in with a QR code | Only with a code |
| A window to connect | Only the command in the terminal |
| New messages at once | They come at the next look, within about 15 seconds |
