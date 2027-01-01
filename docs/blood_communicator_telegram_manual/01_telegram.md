# Telegram in Your Hero

**Your Hero brings the chats of your Telegram account into `hchat`, our window for chats. You read them there and answer them there, as yourself.**

> **Part of Hero OS.** [Hero OS](https://bloodos.twin.tf/hero-os/) is all our apps together: one place to work for people and agents, on a machine that is yours. Such a machine is called a *Hero*.

> **Status: partly ready.** Your Hero can make the secure line with the servers of Telegram: that was tried with the real ones. Signing in, pulling in chats and sending are tested only with answers that are kept in the tests. They were not used with a real account yet. Try it first with an account that is not important.

## Why we made it

In `hchat` you write straight from one Hero to another. But most of your friends have no Hero, and some of them are on Telegram. Without this you would have your chats in two places.

## What it does

| You do in `hchat` | What happens in Telegram |
|---|---|
| Read a chat | The others see that you have read it |
| Write a message | It is sent in your name |
| Reply to a message | It is a reply there too |
| Pin or mute a chat | Nothing: that is only on your Hero |
| Delete a chat | Nothing: it is gone on your Hero, and comes back when somebody writes again |

A chat of Telegram says **on Telegram** or **group on Telegram** below its name. The first time, the 30 chats where something was said last come in. [What comes in and what is sent](03_data.md) has the rest.

## How it fits together

<!-- mdbooklet:image width="100%" align="center" caption="The way of a message. Telegram has all of it" -->
![Ann writes to Telegram, hcommunicator on your Hero asks Telegram for it, and you read it in hchat](svg/parts.svg)

1. Ann writes to you in the Telegram app. Telegram gets the message and keeps it.
2. `hcommunicator`, the service for messages on your Hero, is signed in as a device of yours, as the app on a second phone is. It asks for new messages every 15 seconds.
3. It keeps the text on your disk, and you read it in `hchat`. Photos and files stay at Telegram.
4. Your answer goes the same way back.

**So Telegram has these messages, as it does now.** Only chats from Hero to Hero have no company in the middle. Secret chats of Telegram never come here: they are only on the phone where they began.

## What makes it different

- **It is you, and not a bot.** The others see your name, and nothing changes for them.
- **No server of ours is in between.** Your Hero talks straight to Telegram.
- **Your password is not kept and not sent.** Telegram gets only a proof that you know it.
- **A message is shown once,** also when the line breaks and your Hero sends it again. It has a number of its own, which Telegram sees.

The Telegram app itself does much more: photos, files, calls, and messages that come at once.

## How far it is

- **Tried with the real servers:** only the secure line.
- **Tested, with kept answers of Telegram:** signing in, chats, answers and sending.
- **Never tried:** a real account.
- **Missing:** photos, files and voice messages, beginning a new chat, seeing that a message was changed or deleted, and a window to connect. You connect in the terminal.

## Where to go

| You want to | Read |
|---|---|
| connect your account, or disconnect it | [Connect and disconnect](02_connect.md) |
| know what comes in, where it is kept, and what does not work | [Data, keys and limits](03_data.md) |
| know how `hchat` works | the chapter Chat in [the book of Blood Communicator](https://publisher.twin.tf/osblood/communicator/) |
