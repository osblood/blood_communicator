# Groups That Reach Everyone

**Built since 29 December 2026: messages, members, administrators, ticks, opening the router, and Heroes that only keep copies. Not yet: files. Tested with four real Heroes in containers on one machine, never between two machines.**

**First a message gets three copies. Then the members fetch from each other what they lack, until every one of them has everything. Each can see exactly what it lacks, so nothing goes missing unseen.**

![How a message reaches a group, before and now](images/group_delivery.svg)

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
| A call was lost, a Hero crashed | each Hero compares lists with one random member: every 30 seconds as long as somebody lacks something, else every 5 minutes |
| Back after a month | it compares lists with whoever is on, and fetches all of it |

**Being a member is the subscription.** Nobody keeps a list of who must still get what, so there is nothing to expire.

## You Are in a Group Now

**An administrator adds you, and your Hero hears it: a hello, with the name of the group and who has it.** From then on your Hero fetches everything itself, from any member that is on.

- **You see all that was said before.** Always, there is no setting for it. It is there to read, and does not count as unread.
- **The hello waits as long as it takes**, also when you are away for months. Any member can bring it, once an administrator has added you.
- It must come from one of your contacts. From somebody else it waits until you let them in.
- Added again after you were taken out, you get what was said meanwhile too.

This is a subscription: a group is what you subscribe to, being a member is having subscribed, and the hello tells you so.

## What You See

| Sign | Means |
|---|---|
| clock | only on your own Hero |
| one tick | **safe: three Heroes have it on disk.** You can go off. In a group of two it is two |
| two ticks | everyone has it |
| two green ticks | everyone has read it |

`groups.member_states` says of each member what they lack, and whether they are away. The window does not show that yet.

**How everyone knows that.** Each member signs its own short list, with how far it has read, and that travels along when lists are compared. So every Hero knows of every other what it has, also of one that it never calls itself.

**After 30 days without a sign a member counts as away.** The ticks no longer wait for them. They stay a member, and get everything when they are back. The 30 days are only about what the ticks wait for.

## Measured in a Model

`scripts/group_simulation.py` plays these rules, and those of before (*today* in the tables). It calls no real Hero. One call in 20 fails.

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

- **Every message is signed by its writer.** Each communicator makes one key for that. An administrator's Hero puts it in the group, once it has heard it from that Hero itself.
- Each message also names the one before it by its fingerprint. Nobody can take one out, or slip one in.
- **Deleting for everyone** takes the text away and leaves the number. The signature is over the fingerprint of the text, so all of it can still be checked.
- **After a restart a Hero first hears from another member** how far its own numbers went, and only then gives out new ones. Else a Hero that was put back from a backup would use a number twice. What it writes meanwhile waits with a clock. **One weak spot is left:** when that first member does not know the last numbers either, one is used twice, and the others refuse what comes after it.

## Members and Administrators

**Each group has an administrator, and can have more. Who makes it is the first one.**

**Every change of the members is a signed entry, like a message.** Each Hero works out the list from the same entries, so all have the same list, in whatever order they came.

| Change | Who |
|---|---|
| Add somebody, change the name of the group | any administrator, freely |
| Take somebody out | any administrator; another administrator only when they became one later |
| Make somebody administrator | any administrator |
| Take that away | an administrator who was one earlier than they were |
| Leave | everyone for themselves |

- **When somebody is taken out**, the entry says up to which number their messages count. So all members keep the same ones.
- **Two administrators change something at the same moment:** both changes hold, unless one takes the other out. Then who was administrator first wins, and what the other changed without having seen it does not count.
- **When the last administrator leaves, it is the one who has been in the group longest.** So a group can always be changed.

## Files

**Not built yet.**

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

**When you are in a group, your communicator tells your router where the other members are, and lets them in to the domain `guest` and nothing else.** By hand that would be 90 settings for a group of 10.

- **A hello alone lets nobody in.** First the signed list of the group must say that somebody is a member.
- **Who may call already gets nothing more**, by a grant of their own or by the one for every key. Your own settings stay.
- **When you close it by hand, it stays closed.** One you blocked is not let in.
- **It is taken back when you are in no group together any more.** Who was taken out can still ask for 30 days, and hears only that they are out.
- **The address of a member stays in your router** after that. It lets nobody in, and another service may use it. Your router also tells each Hero that it knows whose it is.

## A Hero That Is Always On

**An administrator can say of a member that it only keeps copies.** Good for a group that is hardly ever on at the same time.

- It gets each message first, and counts as one of the three copies.
- Nobody waits for it: *everyone has it* and *everyone has read it* are about the people.
- It does not write, and cannot be an administrator. When it is the only one left in the group, it becomes one.
- **It can read everything.** So it must be a Hero that you trust.

## In the Contract

One method for other Heroes does all of it. Writing, passing on, asking and catching up are the same call.

```
# guest
group_hello(hello: GroupHello) -> GroupWelcome     # you are in a group now; the answer is the key you sign with
group_sync(sync: GroupSync)    -> GroupSynced      # at most 1 MB each way; again until nothing is new

# One thing that somebody put in the group. It never changes
Entry = {
  author:     str    # router key
  number:     u64    # 1, 2, 3 of this author, in this group
  before:     str    # fingerprint of number-1
  clock:      u64    # of the member list: a change is one more than all it knew of
  at:         otime
  kind:       str    # chat.text, group.member, group.admin, group.keeper, …
  about:      str    # what it answers, changes or deletes
  body_print: str    # fingerprint of body
  body:       str    # ""=deleted
  signature:  str    # over all but body
}
```

- **Three copies are only true when they are on the disk.** The answer waits for that.
- Chats with one contact, mail and invitations stay as they are.

## Why Not Something Else

| Way | Why not |
|---|---|
| The writer to each, as today | see chapter 5 |
| One Hero keeps the group, as hero_communicator does | when that Hero is off, nobody in the group hears anything |
| A repository of blood_foundry for each group | it syncs well, but each message would be a commit, and it cannot say who has what. **Good for a shared folder of the group, later** |
| A message bus of the router | it forgets what was not fetched |

## In What Order to Build It

| Step | Brings | |
|---|---|---|
| 1 | entries, signatures, `group_sync`, the hello, members and administrators, ticks | **built** |
| 2 | joining opens the router, and Heroes that only keep copies | **built** |
| | four Heroes in containers, with a pulled cable and killed programs: chapter 10 | **done** |
| | Heroes on two machines, and a real power cut | |
| 3 | files, and opening them in Blood Office | |
| 4 | signals, and the door for agents: chapter 8 | |
| 5 | old groups move over. **Until then a group from before 29 December works as it did** | |

**How step 1 was tested.** Twelve Heroes, each on for a third of the time. One answer in four gets lost, they are restarted at random, and one is put back from an old backup. In between they write. At the end all twelve had every message, in eight different runs. Only what the restored one had written and nobody else had yet may be gone.

**Four real Heroes in containers then showed three faults that this could not**, for there only one Hero did something at a time:

| Fault | Now |
|---|---|
| A list could be written over a newer one. After some 260 messages at full speed **no member could write any more**, for good | everything that reads a group and writes it back is one step. A Hero that was stuck mends itself when it starts |
| Who joined was refused for a moment, and then left alone for a minute | asked again after 2 seconds, then 4, 8, up to a minute |
| A Hero that was off held up the others for some 40 seconds | we knock first, and wait 4 seconds. A message was safe within 7 seconds, mostly within 3 |

Not tried yet: two machines, a real power cut, and more than twelve members with the real code.

## Decided on 29 December 2026

| | |
|---|---|
| May the communicator open the router for the members of a group you join? | **yes**, for `guest` only |
| May a member be a Hero that is always on, and only keeps copies? | **yes**, as a choice |
