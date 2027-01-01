# Overview

**Blood Communicator holds the calendar, contacts, mail, and chats of one person on their own Hero. Heroes talk to each other directly over `hero_router` — there is no central server in the middle.**

> **Part of Hero OS.** [Hero OS](https://bloodos.twin.tf/hero-os/) is all our apps together: one place to work for people and agents, on a machine that is yours. `hcommunicator` is one of them, and so are its windows `hmail`, `hchat`, `hcal` and `hcontacts`.

| App | Works like | Role | Ch. |
|---|---|---|---|
| `hcal` | Google Calendar | Day, week, month, schedule; invites and repeats | 2 |
| `hcontacts` | Google Contacts | Address book, labels, Hero pairing, trust gate | 3 |
| `hmail` | Gmail | Threaded Hero mail, labels, drafts, search | 4 |
| `hchat` | Telegram | Direct chats, reliable groups, shared resources | 5 |
| `hcommunicator` | Daemon | Serves all RPC domains, outbox, and group sync | 6, 7, 12 |

## The Communicator Suite

Every desktop app is a native BloodHeroUI window backed by the single `hcommunicator` daemon running on your Hero.

```mindmap
# Blood Communicator
- hcal (Calendar)
  - Day, week, month, schedule
  - Invitations & repeats
- hcontacts (Contacts)
  - Address book & labels
  - Hero trust & blocking
- hmail (Mail)
  - Threaded inbox & labels
  - 5-second Undo & search
- hchat (Chat & Groups)
  - 1:1 & reliable groups
  - Delivery ticks & Foundry links
- hcommunicator (Service)
  - Foundry + SQLite store
  - Outbox & peer group sync
```

## Five-Minute Walkthrough

Follow these five steps to start the service, pair with another Hero, and try all four desktop apps.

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

## Gmail, Telegram and WhatsApp

Each has a book of its own:

| Book | Status |
|---|---|
| [Gmail in Your Hero](../blood_communicator_gmail_manual/01_gmail.md) | Partly ready: read and answer Gmail in `hmail`. Not used with a real account yet |
| [Telegram in Your Hero](../blood_communicator_telegram_manual/01_telegram.md) | Partly ready: text chats in `hchat`. Not used with a real account yet |
| [WhatsApp and Your Hero](../blood_communicator_whatsapp_manual/01_whatsapp.md) | Coming soon: nothing in this program yet |

## What Is Built, and What Is a Plan

| Chapters | Scope |
|---|---|
| 2 to 6 | What works today across `hcal`, `hcontacts`, `hmail`, `hchat`, and Hero-to-Hero RPC. Each chapter notes what is still missing |
| 7 | Reliable peer-to-peer groups: **built** for messages, admins, keepers, and automatic router gates; files are planned next |
| 8 | **Proposal**: structured group signals and an event feed for local AI agents |
| 9 | Complete feature matrix and automated test summary |
| 10 to 11 | Multi-Hero container integration tests (`groups_boxes`) and `hflow` test scripts |
| 12 | Generated OSchema SVG diagrams for all 10 service domains |

## Words

| Word | Means |
|---|---|
| Hero | The personal machine of one person, holding their own data and services |
| router | `hero_router`: carries binary RPC calls between Heroes and cryptographically proves who calls |
| contact | A person in your address book. Contacts marked *Allowed* may write, mail, and invite you |
| label | A named list of contacts (or mail threads). A contact label has no group chat of its own |
| group | A peer-to-peer chat with up to 200 members where every member converges on the same history |
| member | A Hero participating in a group, optionally marked as an administrator or always-on keeper |
