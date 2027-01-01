# Between Heroes

**One Hero calls a typed binary RPC method directly on another Hero. `hero_router` proves who is calling, and `blood_communicator` decides what that caller is allowed to do.**

| Delivery pattern | Used for and how it behaves |
|---|---|
| **Tell** (outbox) | Messages, mail, calendar invitations, and group hellos — queued locally in `outbox` when the peer is offline and retried automatically |
| **Ask** (live RPC) | Calendars, busy/free slots, booking, and contact cards — queried live when you look and not cached permanently on the caller |

## How a Message Gets There

1. The item is saved locally on your Hero first so your window updates immediately.
2. A lightweight row in `outbox` records *which* peer must hear about *which* item (without duplicating the message body).
3. `hcommunicator` calls `guest.message_put` on the peer's Hero. Once acknowledged, the outbox row is removed and the UI displays *delivered*.
4. If the peer is unreachable, retries back off automatically: 5 seconds, 10 seconds, 20 seconds, up to every 15 minutes, for up to 7 days.

Every delivery call is idempotent — receiving it twice causes no duplicates. If you edit a message three times while Bob is offline, Bob receives the latest version in a single call once he comes back online.

## Letting Another Hero In

Two independent gates protect every Hero. The outer gate belongs to `hero_router` and starts closed; only the Hero owner opens it. On both Heroes:

1. Register the other Hero as a known remote router with `remoting.remote_router_set`.
2. Grant access strictly to the `guest` domain of `blood_communicator` (and nothing else). For a single peer key:

```json
access_grant_set {
  "data": {
    "subject": "<their 64-char router key>",
    "admin": false,
    "access": [
      {
        "service": "blood_communicator",
        "domain": "guest",
        "method": "*"
      }
    ]
  }
}
```

To allow any Hero to send an initial contact request (`subject: "*"`), name each `guest` method explicitly as shown in the repository `README.md`.

**For members of a group, `hcommunicator` manages both router steps automatically.** Chapter 7 details what it opens and when it revokes access.

Behind the router gate sits the communicator's own trust gate: allowed contacts and explicit `access.Grant` rows.

## What the Other Hero Can Never Do

Every domain except `guest` (`contacts`, `access`, `calendar`, `messages`, `mail`, `accounts`, `outbox`, `people`, `groups`) is closed to remote Heroes by a single allowlist rule in `server/main.blood`. The integration test suite invokes every non-`guest` method as a remote Hero and verifies that all 208 methods are refused.

## Good to Know

- **Routers inspect transport payloads.** Messages are authenticated end-to-end by `hero_router` keys, but payloads are not additionally envelope-encrypted between communicators.
- **Crash and power-loss behavior.** State flushes to disk once per second: a process crash loses nothing, while an abrupt machine power cut can lose at most the last second of writes.
- **Verified topologies.** Tested extensively between Heroes on one host and across isolated container networks over Mycelium; cross-internet multi-machine testing is next.
