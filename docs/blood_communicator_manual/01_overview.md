# Overview

**The communicator holds the calendar, contacts, mail and chats of one person, on their own Hero. Heroes talk to each other directly: there is no server in the middle.**

| Program | Works like | Chapter |
|---|---|---|
| `hcal` | Google Calendar | 2 |
| `hcontacts` | Google Contacts | 3 |
| `hmail` | Gmail | 4 |
| `hchat` | Telegram | 5 |
| `blood_communicator` | the service behind all four | 6 |

```bash
make install     # the service and the four windows, into ~/hero/bin
make run         # starts the service
hchat            # opens a window; --dark for a dark one
```

## What Is Built, and What Is a Plan

| Chapters | |
|---|---|
| 2 to 6 | what works today. Each ends with what is missing |
| 7 | groups that reach everyone for sure: **built, but for files and opening the router** |
| 8 | **a proposal**: signals, and a place for agents |
| 9 | the whole list of features, with what was tested |

## Words

| Word | Means |
|---|---|
| Hero | the machine of one person, with their data |
| router | `hero_router`: carries calls between Heroes, and proves who calls |
| contact | a person in your address book. One you have let in may write to you |
| label | a list of contacts. It has no conversation |
| group | a chat with several people. All see the same |
| member | somebody in a group |
