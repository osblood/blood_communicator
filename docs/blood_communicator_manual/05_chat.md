# Chat

**`hchat` provides fast direct messaging and reliable peer-to-peer group rooms for up to 200 members, with delivery ticks, replies, and shared Foundry resources.**

<!-- mdbooklet:image width="100%" align="center" caption="hchat in dark theme: direct conversations and group rooms (Product Design) in the left sidebar, quoted replies, and double green read ticks in the active thread." -->
![hchat dark theme showing Elena Vance conversation with quoted reply and Product Design group in sidebar](img/chat_dark.png)

## What You Can Do

| Action | How it works |
|---|---|
| Write and edit | Press **Enter** to send, **Shift+Enter** for a new line, and **Up** to edit your last message; unfinished text saves automatically as a draft |
| Track delivery | See at a glance whether a message is *on its way*, *delivered*, *read*, or *not delivered* |
| Quote and reply | Reply directly to a specific earlier message so the quoted context appears inline |
| Edit or delete for everyone | Update or erase your own messages across all participants |
| Stay organized | Pin important rooms to the top, mute noisy chats, and search across contact names, group titles, and message text |

Press **Escape** at any time to cancel a reply, edit, or open dialog.

## Groups

| Capability | How it works |
|---|---|
| Create a group | Click the compose icon beside Search, enter a group name, pick contacts (up to 200 members), and click **Create**. You start as administrator |
| Automatic arrival | The group appears automatically on every member's Hero that has accepted you; for others it waits until they accept |
| Full history for newcomers | New members automatically fetch the entire prior history as read without flooding unread badges |
| Administration | Administrators can rename the group, add or remove members, promote/demote other administrators, and configure keeper Heroes |
| Delivery ticks | Clock = only on your Hero; one tick = safely stored on disk on three Heroes; two ticks = every active member has it; two green ticks = everyone has read it |
| Always-on keeper Hero | An administrator can mark a trusted Hero to *only keep copies*: it counts toward the three safe copies, never writes, and never blocks read ticks |
| Shared Foundry resources | Administrators can link Foundry repositories or URIs (`foundry://...`) to the group and run **Sync ACL** to align member permissions |
| Leave cleanly | Leaving keeps the messages you already received locally; if the last administrator leaves, the longest-standing member becomes administrator |
| Sender display names | Shows your own address-book name for a sender when known, falling back to the name assigned when they joined the group |

<!-- mdbooklet:image width="100%" align="center" caption="Group management dialog in light theme (Product Design): administrator role badge, per-member keeper/admin/remove controls, and linked Foundry shared resources with Sync ACL." -->
![hchat Product Design group members and shared resources dialog in light theme](img/chat_group_members_light.png)

**Members replicate messages to one another**, so delivery succeeds even when the original writer goes offline immediately after sending or a member returns after weeks away (Chapter 7). Groups created before 29 December 2026 continue operating in legacy writer-to-member mode (7-day outbox retry, creator-only edits).

**Group membership opens router gates automatically.** When you join a group, `hcommunicator` registers the other members on your router for the `guest` domain only. Only your initial 1:1 pairing with a person requires manual router setup (Chapter 6).

## Chats of Telegram

Text chats of your Telegram account show in `hchat` too, beside those between Heroes: see [Telegram in Your Hero](../blood_communicator_telegram_manual/01_telegram.md). WhatsApp does not work yet: see [WhatsApp and Your Hero](../blood_communicator_whatsapp_manual/01_whatsapp.md).

## Missing

| Feature | Current status |
|---|---|
| **Files and images** | Planned as chunked peer-to-peer blocks with Blood Office integration (Chapter 7) |
| Per-member sync inspector | `groups.member_states` reports exactly who is behind or away, but `hchat` does not display it yet |
| OS notifications | No desktop notification popups when the window is closed or unfocused |
| Rich chat interactions | No emoji reactions, `@` mentions, typing indicators, or clickable URLs |
| Voice and video | No voice notes or audio/video calls |
