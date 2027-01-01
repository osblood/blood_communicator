# Mail

**`hmail` is threaded, Gmail-style mail delivered directly between Heroes. It can also read and answer your Gmail: see [Gmail in Your Hero](../blood_communicator_gmail_manual/01_gmail.md). It does not speak SMTP or IMAP.**

<!-- mdbooklet:image width="100%" align="center" caption="hmail inbox in light theme: Compose button, standard boxes (Inbox, Starred, Sent, Drafts, All mail, Spam, Trash), custom color labels (Release, Urgent), and operator-aware search bar." -->
![hmail inbox in light theme with folders, Release and Urgent labels, and message list](img/mail_inbox_light.png)

## What You Can Do

| Action | How it works |
|---|---|
| Browse boxes and labels | Inbox, Starred, Sent, Drafts, All mail, Spam, Trash, plus custom color-coded labels |
| Threaded conversations | Messages and replies stay grouped in a single thread on both sender and recipient Heroes |
| Compose and reply | Supports To, Cc, and Bcc; Reply, Reply All, and Forward; drafts auto-save as you type |
| Undo send | Recall a newly sent mail within 5 seconds before it leaves your Hero |
| Bulk triage | Archive, apply labels, star, mark read/unread, report spam, or trash one or many threads at once |
| Delivery tracking | Inspect per-recipient status: *delivered*, *on its way*, *waiting until they let you in*, or failure reason |

Bcc recipients remain strictly private: no other recipient sees who received a Bcc copy.

<!-- mdbooklet:image width="100%" align="center" caption="hmail thread view in dark theme: full conversation timeline, applied Inbox and Release badges, quick toolbar actions, and Reply / Forward buttons." -->
![hmail thread view in dark theme showing a two-message conversation](img/mail_thread_dark.png)

<!-- mdbooklet:page-break -->

## Keyboard Shortcuts

| Key | Action |
|---|---|
| `c` | Compose new mail |
| `j` `k` | Next or previous thread |
| `o` or `Enter` | Open selected thread |
| `x` | Toggle selection checkbox |
| `e` `#` `!` | Archive, move to Trash, or mark as Spam |
| `r` `a` `f` | Reply, Reply All, or Forward |
| `u` | Return to thread list |
| `Ctrl+Enter` | Send mail |

## Search Operators

The top search bar accepts plain words, exact phrases in quotes (`"design review"`), and structured filters:

| Operator | Example | Matches |
|---|---|---|
| `from:` | `from:elena` | Sender name or Hero key |
| `to:` | `to:alex` | Recipient in To or Cc |
| `subject:` | `subject:checklist` | Words in the subject line |
| `label:` | `label:release` | Threads carrying a specific label |
| `in:` | `in:trash` | Threads in a specific box (`trash`, `spam`, `sent`, `all`) |
| `is:` | `is:unread`, `is:starred` | Unread or starred threads |

## Missing

| Feature | Current status |
|---|---|
| **Attachments** | Plain text only, up to 256 KiB per message. Of a Gmail mail only the names of its files show |
| **Internet email** | Only over a Gmail account that you connect. No SMTP/IMAP (`hero_communicator` provides that) |
| Rich text formatting | No bold, links, inline images, or bullet formatting |
| Automation | No signatures, scheduled send, inbox rules, or vacation auto-responders |
