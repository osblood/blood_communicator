# blood_communicator

Contacts, calendar and messages of one person, and what others may do with them. Written in Blood.

It does what `hero_communicator` does, in another way. **There are no custom messages between Heroes.** A Hero calls a
method of the other Hero, in the binary protocol, with types from the schema:

| | hero_communicator | blood_communicator |
|---|---|---|
| to another Hero goes | an envelope, of some 25 kinds, each with JSON of its own | a call of a method in the domain `guest` |
| who it is from | the envelope says it, the edge checks it | the router proves it, for each call |
| a shared calendar | a copy at the other Hero, sent again at each change | asked for when somebody looks |
| when the other Hero is off | the envelope waits | a row in `outbox` says *what* it must still hear; the call is made from the data as it is then |

**No Hero uses it yet.** It has a contract of its own, so it does not take the place of `hero_communicator`.

## The domains

| Domain | Who may call | What |
|---|---|---|
| `contacts` | we | contacts, groups, who asked to be let in, our own card |
| `access` | we | grants: who may do what |
| `calendar` | we | calendars, events, invitations, when others may book |
| `messages` | we | conversations and messages |
| `outbox` | we | what other Heroes must still hear |
| `people` | we | the methods of `guest`, asked at the Hero of a contact |
| **`guest`** | **everybody** | all that another Hero can do here |

*We* is this Hero and its admins. That is one rule in `server/main.blood` (`may_call`): all is closed but `guest`. A new
domain is closed until somebody opens it there, and a test holds every method to it.

## What others can do

| Method of `guest` | Who |
|---|---|
| `visitor_whoami`, `contact_ask` | everybody |
| `card_get`, `message_put`, `message_read`, `invite_put` | a contact with `trust = allowed` |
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

## Two things to set on hero_router

hero_router has a gate of its own before ours, and it is closed. **This program does not open it: that is for the owner
of the Hero.**

1. **To be called:** a grant for `blood_communicator/guest/<method>`, for the key of one Hero, or for `*`. In a grant for
   `*` each method stands by its own name. Without one for `*` a stranger cannot ask to be let in.
2. **To call:** the other Hero must be a remote of our router. Else the outbox says *this router knows no Hero ...*.

## Work on it

```bash
make build
make check              # schema, lint and unit tests
make test-integration   # a service of its own under hero_proc, called as another Hero
make run                # installs it and starts it
```

| File in `server/` | What |
|---|---|
| `door.blood` | who calls, and what they may do. **All of `guest` goes through it** |
| `guest_live.blood` | the methods for others |
| `outbox.blood`, `heroes.blood` | telling other Heroes, and the way to them |
| `agenda.blood`, `repeat.blood` | busy times, free times, repeating events |
| `two_heroes_tests.blood` | two Heroes in memory that call each other |

## Not there yet

- **Never done between two real Heroes.** Tested are two Heroes in memory, and a real server that is called with the key
  of another Hero. The network between them is not.
- From `hero_communicator`: group chats and channels, files with a message, internet mail, Telegram and WhatsApp, notes,
  tasks, notifications, live updates for a screen, import of contacts and calendars, search by ledger name. There is no
  screen (happ) either.
- **Repeating events:** daily and weekly only, in UTC. So a weekly event moves an hour with summer time, and so do the
  opening hours of a `BookingRule`. Other rules are refused.
- **The router sees what is sent**, as with every call between Heroes. `hero_communicator` seals its envelopes; that is
  gone with them.
- Other Heroes are told one after the other. One that does not answer holds up the rest for up to 8 seconds in a round.
- `contact_delete` is refused while there is a conversation. Use `contact_trash`.
