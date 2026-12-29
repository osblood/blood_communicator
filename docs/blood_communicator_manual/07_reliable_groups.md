# Groups That Reach Everyone

**A proposal of 29 December 2026. Nothing of this chapter is built.**

**First a message gets three copies. Then the members fetch from each other what they lack, until every one of them has everything. Each can see exactly what it lacks, so nothing goes missing unseen.**

![How a message reaches a group, today and as proposed](images/group_delivery.svg)

## The Idea

**Each member numbers their own messages in a group: 1, 2, 3, without a gap.** So all that a Hero has of a group fits in one short list:

```
Ann 1..214    Bob 1..87    Eve 1..12
```

Two Heroes compare their lists. If one has *Ann 1..214* and the other *Ann 1..210*, four messages are missing, and it is known which. The one gives them to the other.

That one step does everything:

| Situation | What happens |
|---|---|
| Something new | its writer compares lists with two others, and so they get it |
| Passing it on | who got something new compares lists with three others |
| A call was lost, a Hero crashed | each Hero compares lists with one random member every 30 seconds while the window is open, else every few minutes |
| Back after a month | it compares lists with whoever is on, and fetches all of it |

**Being a member is the subscription.** Nobody keeps a list of who must still get what, so there is nothing to expire.

## What You See

| Sign | Means |
|---|---|
| clock | only on your own Hero |
| one tick | **safe: three Heroes have it on disk.** You can go off. In a group of two it is two |
| two ticks | everyone has it |
| two blue ticks | everyone has read it |

A press on the ticks shows who has it, and who does not yet.

**How everyone knows that.** Each member signs its own short list, with how far it has read, and that travels along when lists are compared. So every Hero knows of every other what it has, also of one that it never calls itself.

**After 30 days without a sign a member counts as away.** The ticks then say "everyone but Eve, away since 3 December". She stays a member, and gets everything when she is back. The 30 days are only about what the ticks wait for.

## Measured in a Model

`scripts/group_simulation.py` plays these rules, and today's. It calls no real Hero. One call in 20 fails.

**All are on.** Rounds of one second:

| Members | Until all have it, middle | Worst | The writer sends it | Any Hero sends it at most | Today the writer sends it |
|---|---|---|---|---|---|
| 5 | 3 | 86 | 2 times | 3 times | 4 times |
| 10 | 22 | 59 | 2 times | 3 times | 9 times |
| 50 | 24 | 57 | 2 times | 5 times | 49 times |
| 200 | 33 | 59 | 2 times | 5 times | 199 times |

**Real days.** Each is on for some hours a day, at a time of their own, and one day in five not at all. In hours until all have it:

| Members, hours a day | The last member comes on | Proposed: middle | Worst | Did not reach all | Today: did not reach all |
|---|---|---|---|---|---|
| 10, 12 hours | 32 | 33 | 83 | 0 of 68 | 4 of 68 |
| 10, 8 hours | 36 | 37 | 82 | 0 of 64 | 64 of 64 |
| 50, 8 hours | 58 | 59 | 149 | 0 of 321 | 321 of 321 |
| 50, 8 hours, two away for 25 days | 419 | 419 | 610 | 0 of 328 | 328 of 328 |
| 50, 3 hours | 64 | 89 | 291 | **5 of 335** | 335 of 335 |
| 50, 3 hours, one is always on | 64 | 65 | 152 | 0 of 335 | 329 of 335 |

- **With 8 hours a day or more it is about an hour behind the best that is possible**: nobody can have a message before they come on.
- *Did not reach all* means that at least one member lacked it when the 30 days of the model were over. Today that is when two people are never on at the same time.
- **The weak spot is a group that is hardly ever on.** The five are not lost: they still wait for two Heroes to meet. **One member that is always on takes that away.**
- **Three copies are not always there at once**, because not enough others are on. That was so for 13 of 64 messages in the group of 10 with 8 hours, and for 9 with one that is always on. The clock stays until they are there.

## What No Rule Can Do

- When you write while nobody else is on, there is one copy: yours. The clock says so.
- When all three Heroes with a message are destroyed before a fourth has it, it is gone.
- A member can keep what they got, also after they are taken out.

## Whom to Believe

Bob's Hero now brings you a message of Ann. The router proves only that Bob calls. So:

- **Every message is signed by its writer.** Each communicator makes one key for that. It stands in the list of members.
- Each message also names the one before it by its fingerprint. Nobody can take one out, or slip one in.
- **Deleting for everyone** takes the text away and leaves the number. The signature is over the fingerprint of the text, so all of it can still be checked.
- **After a restart a Hero first hears from another member** how far its own numbers went, and only then gives out new ones. Else a Hero that was put back from a backup would use a number twice.

## Members and Administrators

**The list of members is a document with versions: 1, 2, 3. Each names the one before it and is signed by an administrator.** It travels like messages do.

| Change | Who |
|---|---|
| Add or remove somebody, the name of the group | any administrator |
| Make somebody administrator | any administrator |
| Take that away | an administrator who was one earlier than they were |
| Leave | everyone for themselves |

- **An invitation is brought by any member**, not only by who made it. It waits as long as it takes.
- **It shows by itself** when you have let in who invites you. From a stranger it is a question first.
- **When somebody is taken out**, the list says up to which number their messages count. So all members keep the same ones.
- **Two administrators change it at the same moment:** the version of the one who has been administrator longest wins, everywhere. The other's Hero makes its change again on top. So somebody who was taken out cannot bring back an old list.
- The group goes on when the Hero of its maker is gone, as long as there is another administrator. **The window asks for a second one** when a group has four members.

## Files

**A file travels apart from its message. The message has its name, size and fingerprint, and comes first.**

- It goes in blocks of 1 MB, each with a fingerprint of its own. A call between Heroes takes 2 MB at most.
- **Blocks come from several members at the same time**, so the writer does not send all of it to all.
- **A file is safe like a message: on three Heroes.** The two that get it first take it, whatever its size.
- Up to 25 MB each member fetches it by itself. A larger one waits for a press, and shows who has it.
- **For 30 days nobody clears a file away by themselves.** After that a Hero may, when it knows of three others that have it. The one who sent it keeps it.

### Opening One

| Kind | A press |
|---|---|
| `.xlsx` `.docx` `.pptx` | opens it in Blood Office, when that is installed here |
| pictures | shows it in the chat, and large when pressed |
| other documents | opens it with the program of the system |
| programs and scripts | only saves it |

**You open a copy**, for Ctrl+S in Blood Office writes over the file that it opened. When it changed, the chat asks: *put it back in the group?* That is a new version, under the same message. When two people did that at once, both versions stand there.

## Letting the Routers Know

Today each owner lets each other Hero in by hand: 90 settings for a group of 10. With these rules a member needs only a few others, but the more, the better.

**Proposal: when you join a group, your communicator asks your router to let its members in, to the domain `guest` and nothing else.** It takes that back when you leave. blood_foundry does the same when you share a repository. So far this program never opened the router: that is for the owner to decide.

## In the Contract

One method for other Heroes does all of it. Writing, passing on, asking and catching up are the same call.

```
# guest
# What we have, and what we think you lack. The answer comes when that is on the disk.
group_sync(sync: GroupSync)   -> GroupSynced                 # at most 1 MB each way; more=ask again
file_blocks(ask: BlockAsk)    -> [bin]        @readonly      # at most 1 MB

GroupSync = {
  group_key: str
  have:      [MemberHas]   # each signed by the member it is about
  roster:    [Roster]      # versions of the member list that you may lack
  entries:   [Entry]       # messages that you may lack
}

# One thing that somebody put in the group. Never changes
Entry = {
  author:     str          # router key
  number:     u64          # 1, 2, 3 of this author, in this group
  before:     bin          # fingerprint of number-1
  at:         otime
  kind:       str          # chat.text, chat.file, calendar.event, … see chapter 8
  about?:     EntryRef     # what it answers, changes or deletes
  body_print: bin          # fingerprint of body
  body:       bin          # not in the signature: empty when deleted
  signature:  bin          # over all but body
}
```

- **Three copies are only true when they are on the disk.** The store writes to the disk once a second. The answer waits for that.
- An answer to something you do not have yet waits until that is there. Messages stand in the order of their time, but never before what they answer.
- Chats with one contact, mail and invitations stay as they are.

## Why Not Something Else

| Way | Why not |
|---|---|
| The writer to each, as today | see chapter 5 |
| One Hero keeps the group, as hero_communicator does | when that Hero is off, nobody in the group hears anything |
| A repository of blood_foundry for each group | it syncs well, but each message would be a commit, and it cannot say who has what. **Good for a shared folder of the group, later** |
| A message bus of the router | it forgets what was not fetched |

## In What Order to Build It

| Step | Brings | Shown by |
|---|---|---|
| 1 | entries, signatures, `group_sync`, member list, ticks | the model again, now with the real code: 50 Heroes in memory that go on and off, crash, lose calls, are put back from a backup. None may lack anything at the end |
| 2 | joining opens the router; three Heroes on two machines | a real group, a pulled cable, a power cut |
| 3 | files, and opening them in Blood Office | 1 GB to ten members, with the writer off half way |
| 4 | signals, and the door for agents | chapter 8 |
| 5 | old groups move over | each group once, by who made it |

## To Decide

| | Proposed |
|---|---|
| 1. May the communicator open the router for the members of a group you join? | **yes**, for `guest` only |
| 2. Does a new member see what was said before? | **yes**, and the maker of a group can say no |
| 3. May a member be a Hero that is always on, and only keeps copies? | **yes**, as a choice. It can read the group, so it must be one you trust |
