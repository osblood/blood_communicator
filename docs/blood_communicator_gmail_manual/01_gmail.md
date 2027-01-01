# Gmail in Your Hero

**Your Hero brings the mail of your Gmail account into `hmail`, our window for mail. You read it there, answer it there, and both sides stay the same.**

> **Part of Hero OS.** [Hero OS](https://bloodos.twin.tf/hero-os/) is all our apps together: one place to work for people and agents, on a machine that is yours. Such a machine is called a *Hero*.

> **Status: partly ready.** All of it is tested with answers of Google that are kept in the tests. It was not used with a real Gmail account yet. Try it first with an account that is not important.

## Why we made it

`hmail` brings letters straight from one Hero to another. But most of your friends have no Hero. They write to your Gmail address. Without this you would read your mail in two places.

## What it does

| You do in `hmail` | What happens in Gmail |
|---|---|
| Read a mail | It is read there too |
| Give it a star, or take it away | The same |
| Archive it, or put it in Spam or Trash | The same |
| Give it a label that came from Gmail | The same |
| Write to a mail address, or answer a mail | Gmail sends it, and it is in Sent there |

What you do in Gmail shows in `hmail` at the next look, once a minute. The first time the newest 1000 mails come in. [What comes in and what is sent](03_data.md) has the rest.

## How it fits together

<!-- mdbooklet:image width="100%" align="center" caption="The way of a mail. Google has all of it" -->
![Ann writes to Gmail, hcommunicator on your Hero asks Google for it, and you read it in hmail](svg/parts.svg)

1. Ann writes to your Gmail address, from any mail program. Google gets the mail and keeps it.
2. `hcommunicator`, the service for messages on your Hero, asks Google for what is new.
3. It keeps the text on your disk, and you read it in `hmail`. The files of a mail stay at Google.
4. Your answer goes the same way back: Gmail sends it, in your name.

**So Google sees these mails, as it does now.** Only mail from Hero to Hero has no company in the middle.

## What makes it different

- **No server of ours is in between.** Your Hero talks straight to Google.
- **Your Hero never sees your Google password.** You say yes on a page of Google. The key that Google then gives is kept encrypted.
- **You can let it only read.** Then it asks Google for no other right, and it can change and send nothing.
- **It does not send twice when it is not sure.** When the line breaks at the wrong moment, it says so, and you look in Gmail.

Gmail itself does more: it opens files, shows mail with its layout, and has all your old mail.

## How far it is

- **Tested, with kept answers of Google:** reading, answering, labels, stars, archive, spam and trash.
- **Never tried:** a real account.
- **Missing:** opening and sending files, formatted text, mail older than the newest 1000, and a window to connect an account. You connect in the terminal.
- **Google asks for some work once:** you make a client of your own in its console.

## Where to go

| You want to | Read |
|---|---|
| connect your account, or disconnect it | [Connect and disconnect](02_connect.md) |
| know what comes in, where it is kept, and what does not work | [Data, keys and limits](03_data.md) |
| know how `hmail` works | the chapter Mail in [the book of Blood Communicator](https://publisher.twin.tf/osblood/communicator/) |
