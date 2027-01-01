# WhatsApp and Your Hero

**WhatsApp does not work in Blood Communicator yet. This book says why, and what can be done.**

> **Status: coming soon.** There is no code for it in this program. `hcommunicator account` has no WhatsApp, and that is on purpose.

## What There Is Today

The older program `hero_communicator`, written in Rust, can link WhatsApp. It works as a linked device, as WhatsApp Web does.

| | In `hero_communicator` |
|---|---|
| Connect | Scan a QR code with your phone, or type a code of 8 letters in the app |
| What is pulled in | Text messages from that moment on. Nothing of before |
| What is sent | Text messages, and that you have read |
| Photos, files, calls | No |
| Where the key is kept | In the file `whatsapp.db` on your Hero, which only your own user can read |
| Disconnect | In the program, or on your phone under **Linked devices** |

These chats are in `hero_communicator`. They do not show in `hchat`.

## Know This First

> WhatsApp has no official way for this. The program speaks the language of WhatsApp Web, without permission of WhatsApp. WhatsApp can block a number that does so. Never use a number that you cannot lose.

## Why It Is Not Here

A linked device of WhatsApp needs four things that Blood does not have:

1. **Noise:** the secure line to WhatsApp.
2. **Signal:** the locks for each person, each device and each group. The keys change with every message.
3. **The packed form** of WhatsApp, and the lists that it keeps the same between devices.
4. **A test with a real phone.** WhatsApp has no test servers, and it changes its language without a word.

With a mistake in the second one, messages are lost for ever, or the number is blocked. So we do not write it half, and we do not say that it works.

## What Can Be Done

| Way | Good | Not good |
|---|---|---|
| **A helper in Rust.** The part for WhatsApp of `hero_communicator` becomes a small service of its own. `hcommunicator` calls it, as it calls other services, and shows the chats in `hchat` | One place for all chats. The hard part is there already | One more program runs. Still without permission of WhatsApp |
| **Use `hero_communicator`** beside this program | Works today | Two places for your chats |
| **The official WhatsApp Business service** | Permitted | Only for a business number, not for your own. It costs money, and WhatsApp must reach your Hero from the internet |
| **Write it in Blood** | No helper | Much work, and work again at each change of WhatsApp |

The first way is the one that we advise. `hchat` can show chats from outside already, because it does that for Telegram.
