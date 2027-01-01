# Telegram in Your Hero

**Your Hero brings the chats of your Telegram account into `hchat`. You read them there and answer them there, as yourself.**

> **Status: partly ready.** Your Hero can make the secure line with the servers of Telegram: that was tried with the real ones. Signing in, pulling in chats and sending are tested only with answers that are kept in the tests. They were not used with a real account yet. Try it first with an account that is not important.

This is not a bot. Your Hero signs in as a device of yours, as the Telegram app on a second phone does.

## What You Can Do

| You do in `hchat` | What happens in Telegram |
|---|---|
| Read a chat | The others see that you have read it |
| Write a message | It is sent in your name |
| Reply to a message | It is a reply there too |
| Pin or mute a chat | Nothing: that is only on your Hero |
| Delete a chat | Nothing: it is gone on your Hero, and comes back when somebody writes again |

A chat of Telegram says **on Telegram** or **group on Telegram** below its name. Your Hero looks for new messages every 15 seconds.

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
