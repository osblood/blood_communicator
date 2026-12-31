# Contacts

**`hcontacts` is your personal address book and the trust gate that decides which other Heroes may write, mail, or invite you.**

<!-- mdbooklet:image width="100%" align="center" caption="hcontacts directory in dark theme: starred contacts pinned at the top, contact labels (Engineering) in the sidebar, and the People on a Hero indicator showing pending requests." -->
![hcontacts directory view in dark theme showing Starred and Contacts lists](img/contacts_dark.png)

## What You Can Do

| Action | How it works |
|---|---|
| Store full contact details | Name, company, job title, city, country, birthday, multiple emails and phone numbers, and private notes |
| Star favorites | Pin important contacts to the top of your address book |
| Organize with labels | Group contacts under labels such as *Engineering*, *Family*, or *Clients* |
| Search | Search across name, organization, city, email, phone number (spaces ignored), and notes |
| Trash with Undo | Deleting moves a contact to Trash with Undo; *Delete for ever* is only available inside Trash |
| Pair with a Hero | Attach a contact's 64-character Hero router key and send a connection request |
| Block | Blocked Heroes receive the same refusal as an unknown stranger and are never told they were blocked |

<!-- mdbooklet:image width="100%" align="center" caption="Contact detail card in light theme: personal details on the left and the On a Hero trust card on the right showing allowed status, Hero key, Ask again, and Block controls." -->
![hcontacts detail card for Elena Vance showing contact details and Hero trust status](img/contacts_detail_light.png)

## Keyboard Shortcuts

| Key | Action |
|---|---|
| `c` | New contact |
| `e` | Edit open contact |
| `#` | Move to Trash |
| `Escape` | Back to contact list |
| `Ctrl+Enter` | Save contact |

## Getting to Know Each Other

1. Ann opens **People** (bottom-left of any communicator window), enters Bob's name and 64-character Hero key, and clicks **Ask**.
2. Bob sees the badge on **People on a Hero**, opens the panel, reviews **They ask to be let in**, and clicks **Accept**.
3. Both Heroes now mark the contact as *May write and invite*, enabling direct chat, mail, and calendar invitations.

Anything Ann sends before Bob accepts waits safely in Ann's local outbox and delivers automatically as soon as Bob clicks **Accept**.

**Routers must know each other first.** Each Hero owner configures the remote router once for a 1:1 peer (Chapter 6). For group members, the communicator opens the router automatically (Chapter 7).

## Rights

Sending messages, mail, and invitations requires only that a contact is *Allowed*. Reading your calendar, booking free slots, or reading a shared contact label requires an explicit `access.Grant` row scoped to a contact, a label, all contacts, or anyone (optionally with an expiration date). Your private contact notes are never shared with anyone.

## Missing

| Feature | Current status |
|---|---|
| **Import** | No import from Google Contacts, mobile address books, or `.vcf` files |
| Duplicate detection | Duplicate entries are not automatically detected or merged |
| Avatars | Contacts display colored monogram circles rather than uploaded photos |
| Name lookup | Adding someone requires their 64-character Hero router key (no ledger name lookup yet) |
| Rights management UI | Access grants work via RPC (`access` domain) but do not yet have a dedicated screen in `hcontacts` |
