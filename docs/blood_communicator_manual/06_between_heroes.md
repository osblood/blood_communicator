# Between Heroes

**A Hero calls a method of the other Hero. The router proves who calls, and the communicator decides what they may do.**

| Way | Used for |
|---|---|
| **Tell** | messages, mail, invitations, groups. When the other Hero is off, it is told later |
| **Ask** | calendars, free times, cards. Asked when you look, and not kept |

## How a Message Gets There

1. It is stored on your own Hero. The window shows it at once.
2. A row in the *outbox* says that Bob's Hero must hear of it. The row has no text in it, only which message.
3. The communicator calls `message_put` at Bob's Hero. When that answers, the row goes away, and you see *delivered*.
4. No answer: again after 5 seconds, then 10, 20 and so on, up to every 15 minutes, for 7 days.

Every call may come twice without harm. A message that you changed three times while Bob was off is told once, as it is then.

## Letting Another Hero In

Two gates stand between two Heroes. The router's gate is closed at first, and only the owner opens it. On both sides:

1. The other Hero is known to the router: `remoting.remote_router_set`.
2. It may call the domain `guest` of the communicator, and nothing else. The README gives the grant for every key, `*`. For one Hero alone it is:

```
access_grant_set {"data": {"subject": "<their router key>", "admin": false,
                           "access": [{"service": "blood_communicator", "domain": "guest", "method": "*"}]}}
```

**For the members of a group the communicator does both by itself.** Chapter 7 says what it opens, and when it closes that.

Behind that is the gate of the communicator: contacts, and rights.

## What the Other Hero Can Never Do

All domains but `guest` are closed to it. The live test tries every one of them as another Hero: 208 methods, all refused.

## Good to Know

- **The routers see what is sent.** It is not sealed from one communicator to the other.
- **A power cut can lose the last second.** What is stored goes to the disk once a second. A crash of the program alone loses nothing.
- It was used between Heroes on one machine, also in containers that only had a network between them. Between two machines it is not tried yet.
