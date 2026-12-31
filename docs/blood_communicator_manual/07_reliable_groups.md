# Groups That Reach Everyone

**Built since 29 December 2026: signed entries, membership and administrators, delivery ticks, automatic router gates, and always-on keeper Heroes. Planned next: peer-to-peer files. Verified across four real Heroes in isolated containers on one machine.**

**First a message gets three durable copies. Then members exchange what they lack with each other until everyone has everything. Because every Hero can see exact sequence gaps, nothing goes missing silently.**

<!-- mdbooklet:image width="100%" align="center" caption="Group delivery comparison: legacy writer-to-everyone fan-out versus peer-to-peer sequence replication across members." -->
![How a message reaches a group, before and now](images/group_delivery.svg)

## The Idea

**Each member numbers its own entries in a group strictly without gaps: 1, 2, 3, …** Everything a Hero holds for a group fits into one compact vector:

```text
Ann 1..214    Bob 1..87    Eve 1..12
```

When two Heroes compare vectors — say one holds *Ann 1..214* and the other *Ann 1..210* — they immediately know the exact four missing entries and transfer them.

That single sync operation handles every case:

| Situation | What happens |
|---|---|
| New message | The writer syncs immediately with two peers, creating three copies |
| Spreading onward | Any Hero that learns something new pushes a sync round to three peers |
| Lost call or crash | Each Hero syncs with one random member every 30 seconds while anyone is behind, or every 5 minutes when caught up |
| Back after a month offline | The returning Hero compares vectors with any online member and pulls everything it missed |

**Being a member is the subscription.** No Hero keeps per-recipient expiration queues, so messages never time out after 7 days.

## You Are in a Group Now

**When an administrator adds you, your Hero receives a `group_hello` carrying the group name and current peers.** From that moment on, your Hero pulls the full history itself from any reachable member.

- **Full history is always included.** Prior entries sync silently and do not inflate your unread counter.
- **The hello never expires**, even if you are offline for months — any online member can deliver it once an administrator adds you.
- **Contact trust still applies.** A hello from an allowed contact activates immediately; a hello from someone else waits until you accept them.
- **Re-adding restores continuity.** If you are removed and later added back, your Hero catches up on everything posted in between.

## What You See

| Indicator | Meaning |
|---|---|
| Clock | Stored only on your own Hero so far |
| One tick | **Safe on disk on three Heroes** (or two in a two-member group); you can safely go offline |
| Two ticks | Every active member has the message |
| Two green ticks | Every active member has read the message |

`groups.member_states` reports each member's exact lag and away status (not yet surfaced in the `hchat` window).

**How every Hero knows the global state.** Each member signs its own vector plus read watermark, and those signed state summaries ride along during every sync. As a result, every Hero learns the status of members it has never contacted directly.

**Away threshold (30 days).** After 30 days with no fresh signed state, a member is treated as *away* so ticks stop waiting on them. They remain a full member and catch up completely whenever they return.

<!-- mdbooklet:page-break -->

## Measured in a Model

`scripts/group_simulation.py` compares these replication rules against the legacy writer-to-everyone fan-out (*Legacy* below) with a 5% call failure rate.

### Writer Fan-Out When All Members Are Online

In one-second rounds with all members online, the writer always sends each message only twice — regardless of whether the group has 5 or 200 members:

```chart
type  = "bar"
title = "Sends per Message by the Writer (All Online)"
x     = ["5 members", "10 members", "50 members", "200 members"]

[[series]]
name = "Reliable Groups (new)"
data = [2, 2, 2, 2]

[[series]]
name = "Legacy Direct Fan-out"
data = [4, 9, 49, 199]
```

| Members | Median rounds to all | Worst rounds | Writer sends | Max sends by any Hero | Legacy writer sends |
|---|---|---|---|---|---|
| 5 | 3 | 86 | 2 times | 3 times | 4 times |
| 10 | 22 | 59 | 2 times | 3 times | 9 times |
| 50 | 24 | 57 | 2 times | 5 times | 49 times |
| 200 | 33 | 59 | 2 times | 5 times | 199 times |

### Intermittent Online Schedules Over 30 Simulated Days

Each member is online only for a fixed number of hours per day on independent schedules and offline one full day in five. The chart below shows the percentage of messages that reached **100% of members** within the 30-day window:

```chart
type  = "bar"
title = "Messages Reaching 100% of Members (%)"
x     = ["10m / 12h", "10m / 8h", "50m / 8h", "50m / 8h + 25d away", "50m / 3h", "50m / 3h + keeper"]

[[series]]
name = "Reliable Groups (new)"
data = [100.0, 100.0, 100.0, 100.0, 98.5, 100.0]

[[series]]
name = "Legacy Direct Fan-out"
data = [94.1, 0.0, 0.0, 0.0, 0.0, 1.8]
```

| Scenario (members, online/day) | Last member online (h) | Reliable median (h) | Reliable worst (h) | Reliable undelivered | Legacy undelivered |
|---|---|---|---|---|---|
| 10, 12 hours | 32 | 33 | 83 | 0 of 68 | 4 of 68 |
| 10, 8 hours | 36 | 37 | 82 | 0 of 64 | 64 of 64 |
| 50, 8 hours | 58 | 59 | 149 | 0 of 321 | 321 of 321 |
| 50, 8 hours, two away 25 days | 419 | 419 | 610 | 0 of 328 | 328 of 328 |
| 50, 3 hours | 64 | 89 | 291 | **5 of 335** | 335 of 335 |
| 50, 3 hours, one keeper always on | 64 | 65 | 152 | 0 of 335 | 329 of 335 |

- **Near-optimal latency.** At 8+ hours/day online, delivery trails the theoretical minimum (when the last member comes online) by roughly one hour.
- **Very sparse groups benefit from one keeper.** With 50 members online only 3 hours/day, 5 of 335 messages were still waiting for overlapping windows at day 30; adding a single always-on keeper eliminates all 5 stalls.
- **Initial three-copy delay.** When fewer than two other peers are online as you send, the clock icon remains until three durable copies exist (13 of 64 messages in the 10-member 8-hour scenario; 9 with a keeper).

## What No Rule Can Do

- If you write while every other member is offline, only your Hero holds a copy until a peer appears (the clock icon makes this visible).
- If all three Heroes holding a message are permanently destroyed before a fourth copies it, that message is lost.
- A removed member keeps whatever history was already synced to their disk before removal.

## Whom to Believe

Because Bob's Hero can relay an entry originally written by Ann, router identity alone proves only that Bob is calling:

- **Every entry is signed by its author.** Each communicator generates a signing key, recorded in the group by an administrator once verified directly from that Hero.
- **Hash-chained per author.** Each entry references the fingerprint (`before`) of its author's previous number, preventing silent omissions or insertions.
- **Delete for everyone preserves integrity.** Deletion clears the message `body` while keeping the entry number, `body_print`, and signature verifiable.
- **Safe numbering after restore.** After a restart, a Hero first queries another member for its highest known sequence number before issuing new numbers, preventing sequence reuse after restoring an old backup. Entries written before that check completes wait with a clock icon. (One edge case remains: if the first contacted peer is itself behind on your last entries, a number could collide and subsequent entries would be rejected by peers.)

## Members and Administrators

**Every group has at least one administrator; the group creator is the first.** Membership changes are signed entries just like chat messages, so every Hero deterministically derives the exact same member list regardless of arrival order.

| Change | Who is authorized |
|---|---|
| Add a member or rename the group | Any administrator |
| Remove a member | Any administrator; removing another administrator requires having become an administrator earlier |
| Promote to administrator | Any administrator |
| Demote an administrator | An administrator who gained admin status earlier |
| Leave the group | Any member (for themselves) |

- **Deterministic cutoff on removal.** A removal entry specifies the highest sequence number accepted from the removed member so all peers agree on the final transcript.
- **Concurrent admin edits.** Independent changes both apply; if two admins simultaneously try to remove each other, the senior administrator wins.
- **Automatic succession.** When the last administrator leaves, the longest-standing remaining member automatically becomes administrator.

## Files

**Planned next — not built yet.**

**Files travel separately from their chat message. The message carries only the filename, byte size, and content fingerprint, so conversation stays instant.**

- Files split into 1 MiB content-addressed blocks (RPC payload limit is 2 MiB).
- **Parallel multi-peer fetching** pulls blocks from several members at once instead of overloading the uploader.
- **Three-copy durability** applies identically to files: the first two peers replicate the complete file regardless of size.
- Files up to 25 MiB auto-download; larger files wait for an explicit click and show which members hold copies.
- **30-day retention floor.** Peers retain blocks for at least 30 days and only prune locally once at least three other peers confirm holding copies (the original sender always retains a copy).

### Opening a File

| File type | Click behavior |
|---|---|
| `.xlsx`, `.docx`, `.pptx` | Opens in Blood Office when installed |
| Images | Inline preview in chat, expanding on click |
| Other documents | Opens in the system default application |
| Executables and scripts | Save only (never executed directly) |

Editing a document opens a working copy so `Ctrl+S` never mutates the immutable received blob; when saved, `hchat` prompts *put it back in the group?* to post a linked revision.

## Letting the Routers Know

**Joining a group configures your router automatically for all group members on the `guest` domain and nothing else.** Doing this by hand for a 10-member group would require 90 separate peer/grant edits.

- **Signed membership required.** A bare `group_hello` opens nothing until the signed group log proves membership.
- **Respects existing settings.** Manual grants and explicit blocks are never overridden.
- **Revoked on departure.** When you no longer share any group with a peer, the communicator withdraws its automatic `guest` grant (removed members get a 30-day window solely to learn they were removed).

## A Hero That Is Always On

**An administrator can mark any trusted member as a keeper (*only keeps copies*).**

- Receives new entries eagerly and counts as one of the three durable copies.
- Excluded from *everyone has it* and *everyone has read it* human tick calculations.
- Cannot post messages or act as an administrator (unless it becomes the sole remaining Hero in the group).
- **Reads group plaintext** — only designate a Hero you fully trust as a keeper.

## In the Contract

Two `guest` RPC methods carry the entire protocol:

```text
# guest domain
group_hello(hello: GroupHello) -> GroupWelcome   # announces membership; returns member signing key
group_sync(sync: GroupSync)    -> GroupSynced    # exchanges up to 1 MiB per round until converged

# Immutable signed group entry
Entry = {
  author:     str    # router key
  number:     u64    # 1, 2, 3 per author in this group
  before:     str    # fingerprint of number - 1
  clock:      u64    # membership Lamport clock
  at:         otime
  kind:       str    # chat.text, group.member, group.admin, group.keeper, ...
  about:      str    # target entry for reply, edit, or delete
  body_print: str    # fingerprint of body
  body:       str    # empty when deleted
  signature:  str    # signed over all fields except body
}
```

- **Durability before acknowledgement.** A sync reply returns only after entries are flushed to disk, so one tick truly means three on-disk copies.
- Direct 1:1 chats, mail, and calendar invitations continue using the simple outbox protocol (Chapter 6).

## Why Not Something Else

| Alternative | Why it was not chosen |
|---|---|
| Direct writer fan-out (legacy) | Drops messages when writer and recipient are never online together for 7 days |
| Single host Hero (`hero_communicator`) | Group stops completely whenever the host Hero goes offline |
| One `blood_foundry` repo per group | Great for shared group files (linked via *Shared resources*), but turning every chat message into a commit lacks per-member delivery/read vectors |
| Router message bus | Ephemeral transport; drops traffic for offline peers |

## Implementation Roadmap

| Step | Scope | Status |
|---|---|---|
| 1 | Signed entries, `group_sync`, `group_hello`, admins, delivery ticks | **Built** |
| 2 | Automatic router gates (`doors.blood`), always-on keeper Heroes, shared Foundry resource links | **Built** |
| — | Four-Hero container resilience suite (pulled cables, killed processes — Chapter 10) | **Done** |
| — | Multi-machine WAN testing and physical power-loss testing | Planned |
| 3 | Chunked peer-to-peer files and Blood Office round-tripping | Planned |
| 4 | Structured signals and local agent feed (Chapter 8) | Planned |
| 5 | Migration of pre-29 December 2026 legacy groups | Planned |

### Faults Caught by Real-Hero Container Testing

In-memory simulation verified 12 intermittent Heroes across 8 randomized runs with 25% packet loss, random restarts, and backup restores. Running four real containerized Heroes concurrently (Chapter 10) uncovered three concurrency bugs that single-threaded simulation could not trigger:

| Fault discovered | Fix landed |
|---|---|
| Concurrent read-modify-write could overwrite a newer group state; after ~260 rapid messages, members locked up | Made group load-and-commit atomic and added self-healing repair on startup |
| Newly joined members hit a brief refusal and backed off for a full minute | Exponential retry starting at 2 s, 4 s, 8 s up to 60 s |
| One offline Hero stalled peer sync loops for ~40 seconds | Added a 4-second reachability knock first; messages now reach three copies within 3–7 seconds |

## Design Decisions (29 December 2026)

| Question | Decision |
|---|---|
| May `hcommunicator` open `hero_router` automatically for group members? | **Yes**, strictly for the `guest` domain |
| May a group designate an always-on Hero that only keeps copies? | **Yes**, opt-in per group by an administrator |
