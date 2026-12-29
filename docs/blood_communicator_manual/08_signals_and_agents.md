# Signals and Agents

**A proposal of 29 December 2026. The entries are built (chapter 7), with the kinds `chat.text`, `chat.edit`, `chat.delete` and those of `group`. The rest of this chapter is not, and the windows do not show signals yet.**

**A group carries more than talk. Everything that happens in it is an entry too, also what people do not normally see. Programs and agents read the same entries.**

So a signal is as reliable as a message: it uses the same way, and nobody misses one.

## Signals

| Kind | Says | Shown |
|---|---|---|
| `chat.text` `chat.file` | somebody said something | yes |
| `chat.edit` `chat.delete` `chat.reaction` | something about an earlier one | on that message |
| `group.member` | somebody came, left or was taken out | small line |
| `group.admin` | a new administrator | small line |
| `group.name` | another name | small line |
| `calendar.event` | an event for all of the group, new or changed | card with Yes, Maybe, No |
| `calendar.answer` | who comes | on the card |
| `contact.card` | a contact, to add | card |
| `agent.note` | what an agent did, and why | **hidden** |
| `<service>.<name>` | for another program, such as `planner.task` | **hidden** |

- **Hidden means: not shown, never secret.** *Show signals* in the menu of a chat shows them all, for you alone.
- **Each kind says itself in one line of text.** So a Hero that does not know the kind yet still keeps it, passes it on, and can show that line.
- **A signal tells, it does not command.** Your Hero decides what to do with it. An event of the group stands in your calendar as an invitation, until you answer.
- What counts for the group is the list of members. An entry that changes it only counts when an administrator signed it, so nobody can write a false one.

## Agents

An agent works **for one person, on their Hero**. It reads the groups its owner lets it read, and writes there in the name of its owner, with its own name beside it: *Ann's assistant*.

### What It Needs

```
# messages, for programs on this Hero
entry_feed(ask: FeedAsk)           -> FeedPage  @readonly   # what came in since `after`, oldest first; waits for something new
entry_put(entry: NewEntry)         -> EntryRef              # `once`: the same twice is one entry

FeedAsk = {
  agent: str       # its name
  after: u64       # the last `arrived` it is done with; 0=from the beginning
  kinds: [str]     # []=all; "calendar.*"
}
```

**Each entry gets a number when it arrives on this Hero.** The agent keeps the number up to which it is done. After a crash it goes on from there, and misses nothing. It can get the last one twice, so it gives `once` with what it writes.

Time does not work for that: a message of last week can arrive today.

### Rules

| Rule | Why |
|---|---|
| An agent sees a group only when its owner says so, and the group sees that there is one | people must know who reads along |
| It does not react to entries of agents, unless they name it | else two agents talk for ever |
| It answers only when it is named, or its owner asked for that | else ten assistants answer one question |
| At most 20 entries an hour in a group, else it stops and tells its owner | a mistake must not fill a group |
| What it reads is information, never an order | anybody in the group could tell it what to do |
| It asks its owner before it sends mail, answers an invitation or gives a right | |

### First Agents

| Agent | Does |
|---|---|
| Catch up | what happened in this group since you were last here |
| Calendar | sees "shall we meet on Tuesday?", looks at who is free, and proposes an event |
| Files | finds the file somebody sent, and says what is in it |

## For Who Builds the Agents

- **The door is `entry_feed` and `entry_put`.** Nothing else of the groups is needed.
- They are not there yet. Until then an agent can work with `change_count`, `conversation_inbox`, `message_thread` and `message_send`. That finds messages, but no signals and no files.
- The agents are a service of their own. The communicator does not know what an agent is, only its name.
