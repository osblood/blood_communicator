# All Features

**Status as of January 2027.**

`✓` Built and usable in the desktop app. `○` Built in the `blood_communicator` service RPC, not yet wired in the desktop window. `–` Not implemented yet.

## Feature Matrix

### Calendar (`hcal`)

| Capability | Status |
|---|---|
| Day, week, month, schedule list, and search | ✓ |
| Multiple color-coded calendars | ✓ |
| Invitations and Yes / Maybe / No answers | ✓ |
| Daily and weekly repeating events | ✓ |
| Monthly/yearly repeats and single-occurrence exceptions | – |
| Reminders | – |
| Share calendar availability / details and allow slot booking | ○ |
| Google Calendar, Outlook, and `.ics` import/export | – |

### Contacts (`hcontacts`)

| Capability | Status |
|---|---|
| Address book, favorites, labels, search, Trash with Undo | ✓ |
| Pair Heroes (Ask / Accept / Decline) and Block | ✓ |
| Fine-grained rights per contact or label | ○ |
| Share contact cards of a label with another Hero | ○ |
| Import (`.vcf` / Google), contact photos, duplicate merge | – |
| Ledger name lookup | – |

### Mail (`hmail`)

| Capability | Status |
|---|---|
| Threads, boxes, custom labels, drafts, Cc/Bcc, 5-second Undo, operator search | ✓ |
| Attachments | – |
| Gmail: read, answer, labels, stars, Trash | ✓ Connect in the terminal. Not used with a real account yet |
| Internet email (SMTP/IMAP) | – |
| Rich text formatting | – |

### Chat and Groups (`hchat`)

| Capability | Status |
|---|---|
| Direct 1:1 chats and groups up to 200 members | ✓ |
| Quoted replies, editing, delete for everyone, delivery and read ticks | ✓ |
| Pin, mute, auto-saved drafts, search | ✓ |
| Reliable peer-to-peer groups, multiple admins, keepers, full history, auto router gates | ✓ (Chapters 7 and 10) |
| Shared Foundry resource linking and ACL sync on groups | ✓ |
| Files and images | – (Chapter 7) |
| Telegram: read, write and reply, text only | ✓ Connect in the terminal. Not used with a real account yet |
| WhatsApp | – |
| Structured signals and agent feed | – (Chapter 8) |
| Reactions, `@` mentions, typing indicators, voice/video calls | – |

### Shared Across All Four Apps

| Capability | Status |
|---|---|
| Light and dark themes (CLI `--dark` flag and in-app toggle) | ✓ |
| Shared *People* Hero-pairing modal | ✓ |
| Desktop notifications outside the window | – |
| Additional UI languages | – |

## Only in Hero Communicator

Features currently present in the legacy `hero_communicator` service but outside `blood_communicator`: broadcast channels, internet email bridges, the WhatsApp bridge, standalone notes and tasks, Google contact/calendar import, ledger name lookup, and sealed envelopes.

## Automated Verification

| Suite | Command | What it verifies |
|---|---|---|
| Server unit & multi-Hero simulation | `make test` | 300+ Blood tests covering rules, outbox, doors, Gmail and Telegram against held answers, and 12-Hero group sync in memory |
| Service integration | `make test-integration` | Live `hcommunicator` under `hero_proc`, verifying remote `guest` calls and refusal of all 208 internal methods |
| Hostless UI harness | `make test-ui-harness` | Effect-driven `CommIo` state and interaction tests across `ui/link`, `hmail`, `hchat`, `hcal`, and `hcontacts` |
| Headless UI visual QA | `make ui-qa` | Deterministic light/dark PNG captures and loading contact strips across all four apps |
| Live window automation | `make test-windows` | End-to-end desktop window tests driving `hcal`, `hchat`, `hcontacts`, and the happ against a running service |
| Two-Hero desktop smoke | `make test-two-heroes` | Two local accounts running `hmail` and `hchat` against two Heroes |
| Four-Hero container suite | `lab test --hflow --scenario groups_boxes` | Four full containerized Heroes over Mycelium with network cuts and process kills (Chapter 10) |
| Multi-machine WAN | *(not run yet)* | Real cross-host internet latency and physical power loss |
