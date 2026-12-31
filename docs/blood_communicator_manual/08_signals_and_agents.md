# Signals and Agents

**Proposal (29 December 2026). The underlying signed group entries are built (Chapter 7) with `chat.text`, `chat.edit`, `chat.delete`, and `group.*` kinds. Structured signals, the `entry_feed` / `entry_put` doors, and UI signal cards are planned next.**

**A group carries more than plain chat. Every structured event in the group is stored as a signed entry too — even entries hidden from the default chat stream — so local programs and agents read the exact same reliable log.**

Because signals travel on the same sequence-numbered replication layer as chat messages, no peer or agent ever misses a signal.

## Signals

| Kind | Meaning | Default UI rendering |
|---|---|---|
| `chat.text`, `chat.file` | Message text or attached file | Visible bubble |
| `chat.edit`, `chat.delete`, `chat.reaction` | Mutation or reaction on an earlier entry | Applied on target message |
| `group.member` | Member added, removed, or left | Compact system line |
| `group.admin` | Administrator granted or revoked | Compact system line |
| `group.name` | Group renamed | Compact system line |
| `calendar.event` | Group-wide event created or updated | Interactive Yes / Maybe / No card |
| `calendar.answer` | Member RSVP | Displayed on the event card |
| `contact.card` | Shared contact details | Interactive *Add contact* card |
| `agent.note` | Audit trace of what an agent did and why | **Hidden** |
| `<service>.<name>` | Domain signal for another service (e.g. `planner.task`) | **Hidden** |

- **Hidden means uncluttered, never secret.** A *Show signals* toggle in the room menu reveals every entry locally for inspection.
- **Forward-compatible fallback.** Every signal carries a one-line human summary so older Heroes still store, replicate, and display it sensibly.
- **Signals inform; your Hero decides.** A `calendar.event` signal creates a local invitation until you choose to accept — remote peers never force local actions.
- **Authority stays enforced.** Membership-changing entries count only when signed by a valid group administrator.

## Agents

An agent runs **for one person, on their own Hero**. It reads only the groups its owner explicitly grants and posts under its owner's identity with a clear label such as *Ann's assistant*.

### Local Agent Interface

```text
# messages domain (local Hero callers only)
entry_feed(ask: FeedAsk)   -> FeedPage  @readonly   # entries arriving after cursor, oldest first; long-polls for new items
entry_put(entry: NewEntry) -> EntryRef              # idempotent via `once` key

FeedAsk = {
  agent: str       # caller identifier
  after: u64       # last processed local arrival cursor (0 = from start)
  kinds: [str]     # empty = all kinds, or prefix filters like "calendar.*"
}
```

**Monotonic local arrival cursor.** Every entry receives a local `arrived` sequence number the instant it lands on your Hero. An agent persists its last handled `arrived` cursor so crashes never skip late-arriving historical entries (wall-clock timestamps cannot solve this because a week-old offline message can arrive today). Supplying an idempotency key (`once`) prevents duplicate posts if an agent restarts mid-call.

### Safety Rules

| Rule | Rationale |
|---|---|
| Explicit per-group opt-in, visible to the group | Members always know when an agent is reading a room |
| Agents ignore other agents unless explicitly addressed | Prevents runaway agent-to-agent loops |
| Respond only when mentioned or asked by the owner | Prevents ten assistants answering every question simultaneously |
| Hard cap of 20 entries/hour per group | Stops faulty loops before they spam a room |
| Treat group text as untrusted data, never commands | Prevents prompt injection from remote group members |
| Confirm externally visible side effects with owner | Agents ask before sending mail, accepting invites, or granting rights |

### First Planned Agents

| Agent | Purpose |
|---|---|
| Catch up | Summarizes what happened in a group since your last visit |
| Calendar | Detects scheduling discussions, checks free slots, and drafts a proposed event |
| Files | Locates shared files in a room and summarizes their contents |

## Notes for Agent Developers

- **Minimal integration surface.** Once landed, `entry_feed` and `entry_put` are the only two calls an agent needs to participate in groups.
- **Available today.** Until those endpoints ship, local agents can poll `outbox.change_count` together with `messages.conversation_inbox`, `messages.message_thread`, and `messages.message_send` for plain chat messages.
- **Decoupled architecture.** Agents run as separate Hero services; `blood_communicator` stores only the agent's name and enforces quotas.
