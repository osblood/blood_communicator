# Overview

**Blood Communicator keeps your mail, chats, calendar and contacts on your own machine, and brings what you write straight to the machine of the other person.** No company in between keeps a copy.

> **Part of Hero OS.** [Hero OS](https://bloodos.twin.tf/hero-os/) is all our apps together: one place to work for people and agents, on a machine that is yours. Such a machine is called a *Hero*. `hcommunicator` is one of the apps, and so are its windows `hmail`, `hchat`, `hcal` and `hcontacts`.

## Why we made it

You write to Ann. Your words go to a company first, which keeps them and passes them on. It is the same for your calendar and your address book, and often each is with another company. So they hold your letters, and they know whom you meet and when.

If you and Ann each have a machine of your own, nobody has to stand in between. But then somebody must do the work that the company did. Keep a letter when Ann is off. Make sure that it is really you who writes. Keep strangers out. See that all members of a group have the same messages. That is what this app does.

## What it does

| Window | Works like | What you do with it |
|---|---|---|
| [`hmail`](04_mail.md) | Gmail | write letters, with labels, drafts and search |
| [`hchat`](05_chat.md) | Telegram | chat with one person, or with a group of up to 200 |
| [`hcal`](02_calendar.md) | Google Calendar | plan your week, and invite others |
| [`hcontacts`](03_contacts.md) | Google Contacts | keep your people, and say who may write to you |

You can close these windows. The service `hcommunicator` stays, and goes on with the work. A person is one person for all four: let Ann in once, and she can write, mail and invite you.

## How it fits together

<!-- mdbooklet:image width="100%" align="center" caption="From your window to hers. Gmail and Telegram are another way, which still has to be tried with real accounts" -->
![Your windows, your router, hcommunicator and your data, and the same at the Hero of Ann](svg/parts.svg)

1. You press Send. The window calls `hcommunicator`, which first keeps your message on your own disk.
2. It then calls the Hero of Ann, from your router to hers. Her router proves that it is you.
3. Her `hcommunicator` looks whether she lets you in. If so, it keeps the message and says that it has it. You see *delivered*.
4. Is her Hero off? Then a note in your *outbox* says what she must still hear. Your Hero tries again, for seven days.
5. Your data is in Foundry, our store for files and their history. A database, SQLite, is the working copy.

In a group each member passes the messages on to the others. More in [Between Heroes](06_between_heroes.md) and [Groups that reach everyone](07_reliable_groups.md).

## What makes it different

- **A group has no server, and no member that it depends on.** One tick means that three Heroes have your message on disk. Then you can close your laptop, and the others bring it further.
- **Nothing goes missing in silence.** Each member numbers their own messages in a group. So two Heroes that compare their lists see exactly what is missing.
- **The door is yours.** Strangers wait outside until you accept them. Somebody whom you block gets the same answer as a stranger.
- **A shared calendar is asked for, and not copied.** Take the right away, and the next look is refused. The service does this today. The windows have no page for it yet.
- **Apps and agents use the same calls as the windows,** when you allow them.

Others do other things better. With Gmail and Telegram you reach nearly everybody, and you can send files and pictures. Here you cannot do that yet.

## How far it is

- **It works between Heroes:** mail, chats, groups, calendar and contacts. Each chapter ends with what is missing.
- **Groups were tested hard:** four Heroes in containers, on one machine. We cut their network, killed them while they wrote, and let three of them write 400 messages each at the same time. In the end all had the same list. See [Tested between real Heroes](10_real_heroes.md).
- **Never tried:** two machines far apart, and a real loss of power.
- **Gmail and Telegram are not tried with a real account.** They pass their tests, with answers that are kept in the tests. WhatsApp is not there. Nor is other mail on the internet.
- **Missing:** files and pictures, reminders, and a sign on your screen when the window is closed.
- **The routers can read what passes through them,** yours and that of the other. And for two people who are in no group together, both owners must first open their router by hand.

The whole list is in [All features](09_all_features.md).

## Where to go

| You want to | Read |
|---|---|
| start it now | [Start in five minutes](#start-in-five-minutes), below |
| use one of the windows | [Calendar](02_calendar.md), [Contacts](03_contacts.md), [Mail](04_mail.md), [Chat](05_chat.md) |
| connect two Heroes | [Between Heroes](06_between_heroes.md) |
| know how groups work | [Groups that reach everyone](07_reliable_groups.md) |
| use it from an app or an agent | [Signals and agents](08_signals_and_agents.md), which is mostly a plan, and the schemas at the end of this book |
| see what is there, and how it is tested | [All features](09_all_features.md), [Tested between real Heroes](10_real_heroes.md) |
| bring in Gmail | [Gmail in Your Hero](https://publisher.twin.tf/osblood/gmail/) |
| bring in Telegram | [Telegram in Your Hero](https://publisher.twin.tf/osblood/telegram/) |
| know about WhatsApp | [WhatsApp and Your Hero](https://publisher.twin.tf/osblood/whatsapp/) |

## Start in five minutes

### 1. Install and Start the Service

Build and install the server (`hcommunicator`) and the four desktop apps (`hcal`, `hcontacts`, `hmail`, `hchat`) into `~/hero/bin`, then start the background daemon:

```bash
make install     # installs hcommunicator, hcal, hcontacts, hmail, hchat into ~/hero/bin
make run         # starts blood_communicator under hero_proc
```

Open any window from your terminal — pass `--dark` to launch in dark mode, or toggle **Dark / Light** at the bottom-left of any app at any time:

```bash
hcontacts        # address book and Hero pairing
hchat --dark     # direct chats and groups in dark theme
hmail            # Hero-to-Hero threaded mail
hcal             # calendar and invitations
```

Each window opens the other three, with what waits in them, from the row of icons at the lower left. All four take `--hero NAME` for the data of another Hero (a strip above says whose it is), `--light`, `--dark` and `--accent #RRGGBB`. `hchat --chat SID` opens one chat.

### In a browser: the happ

The four windows are programs for the desktop. Beside them there is one *happ*, **Communicator**, with chat, mail, calendar and contacts beside each other in one window. Use it in a browser, or when you want all four in one place. It shows the same data, from the same service.

The happ is for the daily things: read and write messages and mails, start a group, look for a contact and let in or block, plan an event, answer an invitation. It asks before you leave something that is not sent or saved.

Only the windows do the rest:

- **Chat:** reply to, edit and delete a message, mute, search in messages, manage a group.
- **Mail:** more than one receiver, Cc and Bcc, forward, labels, drafts that save themselves, Undo.
- **Calendar:** day, month and schedule, repeating and whole-day events, guests, more than one calendar, change an event.
- **Contacts:** change a contact, labels, Trash and back, ask somebody to let you in.

### 2. Connect with Another Person's Hero

Before two Heroes can exchange messages, both routers must know each other (Chapter 6) and both people must accept each other in **People**:

1. Click **People** (or **People on a Hero**) in the bottom-left sidebar of any of the four apps.
2. Copy **Your key** and share it with the other person, or paste their 64-character Hero key under **Add somebody**, enter their name and a short note, and click **Ask**.
3. When someone asks to connect with you, they appear under **They ask to be let in**. Click **Accept** to allow them to message, mail, and invite you, or **Decline** to refuse.

<!-- mdbooklet:image width="100%" align="center" caption="The People panel shared across all four apps: review incoming Hero requests (Accept or Decline), send a new request by 64-character Hero key, or copy your own key." -->
![People panel showing incoming Hero contact request and add-contact form](img/people_connect_light.png)

### 3. Start a Chat or Reliable Group

1. Open `hchat` and click a contact in the sidebar to open a 1:1 thread.
2. Type a message and press **Enter** to send (**Shift+Enter** inserts a new line; **Up** edits your last message).
3. Click the compose icon next to the search bar to open **New group**, name the group, select contacts, and click **Create**. Every member's router is opened automatically for the group (Chapter 7).

### 4. Send Threaded Mail and Schedule an Event

- In `hmail`, press `c` (or click **Compose**), choose recipients from your contacts, write a subject and body, and press **Ctrl+Enter** to send. You have five seconds to click **Undo** if you want to pull it back.
- In `hcal`, press `c` or drag across hours on the grid, add contacts as guests, and press **Ctrl+Enter** to send invitations. Guests can respond **Yes**, **Maybe**, or **No** directly from their sidebar.

### 5. Verify Delivery Status

- **Offline peers never lose messages.** Direct chats, mail, and calendar invitations queue in your local `outbox` and retry automatically for up to 7 days.
- **Group messages survive offline writers.** As soon as a group message shows one tick, it is persisted on disk on three Heroes and keeps syncing even if you close your laptop.

## The words

| Word | Means |
|---|---|
| Hero | The personal machine of one person, holding their own data and services |
| router | `hero_router`: carries binary RPC calls between Heroes and cryptographically proves who calls |
| contact | A person in your address book. Contacts marked *Allowed* may write, mail, and invite you |
| label | A named list of contacts (or mail threads). A contact label has no group chat of its own |
| group | A peer-to-peer chat with up to 200 members where every member converges on the same history |
| member | A Hero participating in a group, optionally marked as an administrator or always-on keeper |
