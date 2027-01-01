# WhatsApp and Your Hero

**WhatsApp does not work in Blood Communicator yet. This book says why, and what can be done.**

> **Part of Hero OS.** [Hero OS](https://bloodos.twin.tf/hero-os/) is all our apps together: one place to work for people and agents, on a machine that is yours. Such a machine is called a *Hero*. Blood Communicator is its app for mail, chats, calendar and contacts.

> **Status: coming soon.** There is no code for it in this program. `hcommunicator account` has no WhatsApp, and that is on purpose.

## Why we made it

It is not made yet, and this is why we want it. In `hchat`, our window for chats, you write straight from one Hero to another. But most of your friends have no Hero, and many people are on WhatsApp. It would be good to have those chats in the same window.

## What it does

**In `hchat`: nothing yet.** The older program `hero_communicator`, written in Rust, can link WhatsApp:

| | In `hero_communicator` |
|---|---|
| Connect | Scan a QR code with your phone, or type a code of 8 letters in the app |
| What is pulled in | Text messages from that moment on. Nothing of before |
| What is sent | Text messages, and that you have read |
| Photos, files, calls | No |
| Where the key is kept | In the file `whatsapp.db` on your Hero, which only your own user can read |
| Disconnect | In the program, or on your phone under **Linked devices** |

These chats are in `hero_communicator`. They do not show in `hchat`.

> WhatsApp has no official way for this. The program speaks the language of WhatsApp Web, without permission of WhatsApp. WhatsApp can block a number that does so. Never use a number that you cannot lose.

## How it fits together

<!-- mdbooklet:image width="100%" align="center" caption="Above what there is today, below a plan" -->
![Today WhatsApp reaches only hero_communicator. In the plan a helper brings it to hcommunicator and hchat](svg/parts.svg)

1. Ann writes in WhatsApp. The company WhatsApp carries her message, today and in the plan.
2. Today only `hero_communicator` can take it in. It is linked to your account as WhatsApp Web is.
3. In the plan that part becomes a small helper. It gives the message to `hcommunicator`, and you read it in `hchat`.

**WhatsApp stays in the middle in each of these ways.** Only chats from Hero to Hero have no company in between.

## What makes it different

Nothing yet. With the plan you would have one window for all your chats, and the text on your own disk. The WhatsApp app itself does more, such as photos and calls, and you use it with permission.

## How far it is

- **In Blood Communicator:** no code, so nothing to try.
- **In `hero_communicator`:** text only, see the table above.
- **The helper:** only a plan, written down in this book.

## Where to go

| You want to | Read |
|---|---|
| know why it is not here | [Why it is not here](#why-it-is-not-here), below |
| know which ways there are | [What can be done](#what-can-be-done), below |
| chat from Hero to Hero today | the chapter Chat in [the book of Blood Communicator](https://publisher.twin.tf/osblood/communicator/) |
| use Telegram in the same window | [Telegram in Your Hero](https://publisher.twin.tf/osblood/telegram/) |

## Why it is not here

A linked device of WhatsApp needs four things that Blood does not have:

1. **Noise:** the secure line to WhatsApp.
2. **Signal:** the locks for each person, each device and each group. The keys change with every message.
3. **The packed form** of WhatsApp, and the lists that it keeps the same between devices.
4. **A test with a real phone.** WhatsApp has no test servers, and it changes its language without a word.

With a mistake in the second one, messages are lost for ever, or the number is blocked. So we do not write it half, and we do not say that it works.

## What can be done

| Way | Good | Not good |
|---|---|---|
| **A helper in Rust.** The part for WhatsApp of `hero_communicator` becomes a small service of its own. `hcommunicator` calls it, as it calls other services, and shows the chats in `hchat` | One place for all chats. The hard part is there already | One more program runs. Still without permission of WhatsApp |
| **Use `hero_communicator`** beside this program | Works today | Two places for your chats |
| **The official WhatsApp Business service** | Permitted | Only for a business number, not for your own. It costs money, and WhatsApp must reach your Hero from the internet |
| **Write it in Blood** | No helper | Much work, and work again at each change of WhatsApp |

The first way is the one that we advise. `hchat` can show chats from outside already, because it does that for Telegram.
