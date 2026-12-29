# blood_communicator

Contacts, calendar, mail and messages of one person, and what others may do with them. Written in Blood.

With two programs for people: **`blood_mail`, which works like Gmail, and `blood_chat`, which works like Telegram.**

It does what `hero_communicator` does, in another way. **There are no custom messages between Heroes.** A Hero calls a
method of the other Hero, in the binary protocol, with types from the schema:

| | hero_communicator | blood_communicator |
|---|---|---|
| to another Hero goes | an envelope, of some 25 kinds, each with JSON of its own | a call of a method in the domain `guest` |
| who it is from | the envelope says it, the edge checks it | the router proves it, for each call |
| a shared calendar | a copy at the other Hero, sent again at each change | asked for when somebody looks |
| when the other Hero is off | the envelope waits | a row in `outbox` says *what* it must still hear; the call is made from the data as it is then |

It has a contract of its own, so it does not take the place of `hero_communicator`.

## The domains

| Domain | Who may call | What |
|---|---|---|
| `contacts` | we | contacts, groups, who asked to be let in, our own card |
| `access` | we | grants: who may do what |
| `calendar` | we | calendars, events, invitations, when others may book |
| `messages` | we | conversations with a contact or a group, and what is said in them |
| `mail` | we | mail between Heroes: threads, labels, drafts, archive, spam, trash, search |
| `outbox` | we | what other Heroes must still hear |
| `people` | we | the methods of `guest`, asked at the Hero of a contact |
| **`guest`** | **everybody** | all that another Hero can do here |

*We* is this Hero and its admins. That is one rule in `server/main.blood` (`may_call`): all is closed but `guest`. A new
domain is closed until somebody opens it there, and a test holds every method to it.

## What others can do

| Method of `guest` | Who |
|---|---|
| `visitor_whoami`, `contact_ask` | everybody |
| `card_get`, `message_put`, `message_read`, `mail_put`, `group_put`, `invite_put` | a contact with `trust = allowed` |
| `message_put`, `message_read` with a `group_key` | who is in that group, also when we do not know them. Only who made the group changes it |
| `busy_list` | right `calendar_busy` or `calendar_read` |
| `event_list` | right `calendar_read`. A private event only ever counts as busy |
| `slot_list`, `event_book` | right `calendar_book`, on a calendar with a `BookingRule` |
| `contact_list` | right `contacts_read`, for one group. Cards only, never our notes |
| `booking_cancel`, `invite_withdraw`, `invite_reply` | who made the booking, sent the invitation, or is a guest of the event |

A right is one row, `access.Grant`: for a contact, a group, all contacts or anyone; for one calendar or all; with an end if
you like. Take the row away and the next call is refused. Somebody blocked has no right at all, and gets the answer that
a stranger gets.

```
grant_set {"subject_kind": "group", "subject_sid": "<Clients>", "right": "calendar_book", "item_sid": "<calendar>"}
```

## Two Heroes

hero_router has a gate of its own before ours, and it is closed. **This program does not open it: that is for the owner
of the Hero.** On each of the two:

1. **To call:** the other Hero is a remote of our router (`remoting.remote_router_set`). Else the outbox says *this router
   knows no Hero ...*.
2. **To be called:** a grant for the key of the other, on `guest` and nothing else:

```
access_grant_set {"data": {"subject": "<their router key>", "admin": false,
                           "access": [{"service": "blood_communicator", "domain": "guest", "method": "*"}]}}
```

A key has one grant: one that is there already gets a rule more, and keeps its `sid`. Without a grant for `*`, a stranger
cannot ask to be let in. Then, in the window: *People*, a name and the key, *Ask*; the other presses *Accept*.

Both routers must be from 28 December 2026 (hero_router `41681f8b`) or later: those ask a service itself what it can do.
An older one looks for it on the build farm, does not find a service in Blood there, and answers `unknown_method`.

**In a group each message goes from its writer to every member.** There is no server in the middle. So the Hero of each
member must be a remote of the others, with a grant.

## The windows

Made with [BloodHeroUI](https://porabuild.com/bloodheroui) 0.2.0. That version does not compile with Blood 0.0.26, so this repo
stays on 0.0.25 until there is a newer one. They call the server of this Hero through hero_router,
and know within a second when something changed (`outbox.change_count`).

| | `blood_mail` | `blood_chat` |
|---|---|---|
| What | inbox, starred, sent, drafts, all mail, spam, trash, labels; threads, reply, reply all, forward, cc and bcc; a draft saves itself; Undo for five seconds after sending | contacts and groups; ticks for delivered and read; answer, change, delete for everyone; pin, mute, search, drafts |
| Keys | `c` write, `j` `k` move, `o` or Enter open, `x` select, `e` archive, `#` delete, `!` spam, `u` back, `r` `a` `f` answer, Ctrl+Enter send | Enter send, Shift+Enter new line, Up change the last one, Escape leave |
| Search | `from:` `to:` `subject:` `label:` `in:trash` `is:unread` `is:starred`, words, `"two words"` | names, and what was said |

| Package | What |
|---|---|
| `mail/`, `chat/` | one window each: `state.blood` what a click does, `view.blood` how it looks |
| `link/` | what they share: the calls, in a task beside the window, and the panel *People* |
| `client/` | the contract as a client, made from `server/gen` |

## Work on it

```bash
make build
make check              # schema, lint and unit tests
make test-integration   # a service of its own under hero_proc, called as another Hero
make run                # installs it and starts it
make install-windows    # blood_mail and blood_chat, into ~/hero/bin
make test-windows       # two people on two Heroes use both: this account, and root of the same machine
```

| File in `server/` | What |
|---|---|
| `door.blood` | who calls, and what they may do. **All of `guest` goes through it** |
| `guest_live.blood` | the methods for others |
| `outbox.blood`, `heroes.blood` | telling other Heroes, and the way to them |
| `letters.blood` | threads, boxes and searching of mail |
| `pulse.blood` | the number that tells a window that something changed |
| `agenda.blood`, `repeat.blood` | busy times, free times, repeating events |
| `two_heroes_tests.blood` | two Heroes in memory that call each other |

## Not there yet

- **Only between Heroes.** `mail` does not reach an address on the internet.
- Between two real Heroes it was used on one machine. Not over the network between two.
- No files with a mail or a message, no formatted text, no reactions, no "is typing", no notification outside the window.
- The calendar has no window yet.
- From `hero_communicator`: channels, internet mail, Telegram and WhatsApp, notes, tasks, import of contacts and calendars,
  search by ledger name.
- Mail and chat read all rows at each change. That is fast for thousands, and was not measured for more.
- **Repeating events:** daily and weekly only, in UTC. So a weekly event moves an hour with summer time, and so do the
  opening hours of a `BookingRule`. Other rules are refused.
- **The router sees what is sent**, as with every call between Heroes. `hero_communicator` seals its envelopes; that is
  gone with them.
- Other Heroes are told one after the other. One that does not answer holds up the rest for up to 8 seconds in a round.
- `contact_delete` is refused while there is a conversation. Use `contact_trash`.
