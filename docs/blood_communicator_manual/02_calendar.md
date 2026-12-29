# Calendar

**`hcal` shows your events and invitations by day, week, month or as a list.**

## What You Can Do

| | |
|---|---|
| Make an event | press on an hour, or pull over several. `c` does it too |
| Move it | pull it to another time or day; pull its end to make it longer. Undo brings it back |
| Repeat it | every day, every weekday, every week or every two weeks, with an end if you like |
| Whole days | press on the strip above the hours |
| Several calendars | each with a color; hide and show them |
| Ask guests | from your contacts. You see who said yes, maybe or no |
| Answer an invitation | Yes, Maybe or No. Yes and Maybe make you busy at that time |
| Keep it to yourself | *private*: others only ever see that you are busy. *Free*: it does not make you busy |
| Search | title, place, text and guests: three months back, nine ahead |

| Key | |
|---|---|
| `c` | new event |
| `d` `w` `m` `a` | day, week, month, list |
| `t` | today |
| `j` `k` | further, back |
| `e` | change the open event |
| Ctrl+Enter | save |

## With Others

- **An event lives with who made it.** The Heroes of the guests have a copy, which follows each change.
- **A guest without a Hero is not asked.** The window says so.
- **Others can look at your calendar when you allow it**: only when you are busy, or also what you do. You can also let them take a free time by themselves. The service does all this; the window has no page for it yet.

```
grant_set {"subject_kind": "contacts", "right": "calendar_busy"}
```

That lets every contact you let in see when you are busy. Take the row away, and the next look is refused.

## Missing

| What | |
|---|---|
| **Reminders** | nothing tells you that an event begins |
| **One single time of a series** | you change or delete the whole series, or end it from one day on |
| Every month, every year | only days and weeks repeat |
| Summer time | a repeating event is kept in UTC, so it moves an hour when the clock changes |
| Pages for sharing and booking, and for the calendars of others | the service has the methods |
| Google, Outlook, `.ics` files | nothing comes in or goes out |
| An event for a group | see chapter 8 |
