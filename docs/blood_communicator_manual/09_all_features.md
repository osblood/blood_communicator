# All Features

**The state on 29 December 2026, commit `b8688b4`.**

✓ is there. ○ the service has it, but no window shows it. – is not there.

| Calendar | |
|---|---|
| Day, week, month, list, search | ✓ |
| Several calendars with a color | ✓ |
| Invitations and answers | ✓ |
| Repeats by day or week | ✓ |
| Repeats by month or year; one single time of a series | – |
| Reminders | – |
| Share a calendar, let others book | ○ |
| Google, Outlook, `.ics` | – |

| Contacts | |
|---|---|
| Address book, stars, labels, search, trash | ✓ |
| Ask, let in, block | ✓ |
| Rights for each contact or label | ○ |
| Cards of a label, shown to others | ○ |
| Import, pictures, doubles | – |
| Find somebody by name | – |

| Mail | |
|---|---|
| Threads, labels, drafts, bcc, Undo, search | ✓ |
| Attachments | – |
| Internet mail | – |
| Formatted text | – |

| Chat | |
|---|---|
| One to one, and groups to 200 | ✓ |
| Answer, change, delete for everyone, ticks | ✓ |
| Pin, mute, drafts, search | ✓ |
| Groups that reach everyone for sure, with administrators, and all that was said before | ✓ new groups, chapters 7 and 10; never tried between two machines |
| Files and pictures | –, chapter 7 |
| More administrators | ✓ chapter 7 |
| Signals, agents | –, chapter 8 |
| Reactions, `@` names, is typing, voice, calls | – |

| Everywhere | |
|---|---|
| Light and dark | ✓ |
| A notice outside the window | – |
| Other languages | – |

## Only in hero_communicator

Channels, internet mail, Telegram and WhatsApp, notes, tasks, reactions, notifications, import from Google, names from the ledger, sealed envelopes.

## What Was Tested

| Test | Result on 29 December 2026 |
|---|---|
| `make test`: unit tests, with many Heroes in memory | 240 passed |
| `make test-integration`: a real service, called as another Hero | all good |
| `ui_test/test_hcal.py`, `test_hcontacts.py`: the windows, used as a person does | all good |
| `make test-two-heroes`: `hmail` and `hchat` between two people | not run for this list. It works on the account of root too |
| `lab test --hflow --scenario groups_boxes`: four real Heroes in containers, chapter 10 | all good |
| Between two machines | never tried |
