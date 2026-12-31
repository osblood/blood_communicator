# Calendar

**`hcal` shows your events and invitations by day, week, month, or schedule list, and syncs invitations directly with guest Heroes.**

<!-- mdbooklet:image width="100%" align="center" caption="hcal in Week view (light theme): mini-month navigator, pending Invitations card with Yes/Maybe/No buttons, color-coded calendars, and scheduled events." -->
![hcal week view showing Work and Team calendars, events, and a pending Design QA Sync invitation](img/calendar_week_light.png)

## What You Can Do

| Action | How it works |
|---|---|
| Make an event | Click an hour slot, drag across several hours, or press `c` (or **+ Create**) |
| Move or resize | Drag an event to another hour or day, or drag its bottom edge to extend it; Undo restores it |
| Repeat an event | Repeat every day, every weekday, every week, or every two weeks, with an optional end date |
| All-day events | Click the strip above the hourly grid |
| Multiple calendars | Create color-coded calendars (*Work*, *Team*, *Invitations*) and toggle visibility in the sidebar |
| Invite guests | Pick guests from your contacts and see each person's **Yes**, **Maybe**, or **No** status |
| Answer invitations | Reply **Yes**, **Maybe**, or **No** directly on the sidebar invitation card. *Yes* and *Maybe* mark you busy |
| Privacy and busy state | Mark an event *Private* (others see only that you are busy) or *Free* (does not block your availability) |
| Search | Search by title, place, description, and guests across three months back and nine months ahead |

## Keyboard Shortcuts

| Key | Action |
|---|---|
| `c` | New event |
| `d` `w` `m` `a` | Switch to Day, Week, Month, or Schedule list |
| `t` | Jump to today |
| `j` `k` | Next or previous period |
| `e` | Edit the open event |
| `Ctrl+Enter` | Save event |

## Sharing and Booking with Others

- **An event lives with its organizer.** Guest Heroes keep a local invitation copy that stays in sync whenever the organizer edits or withdraws the event.
- **Guests without a Hero are flagged.** `hcal` tells you when a listed guest has no Hero key so you know no invitation was sent.
- **Live calendar access is controlled by grants.** You can allow specific contacts, contact labels, or everyone to check when you are busy (`calendar_busy`), read event details (`calendar_read`), or book open slots (`calendar_book`). The `blood_communicator` service supports all of these today; dedicated UI pages for grants and booking rules are planned next.

```json
grant_set {"subject_kind": "contacts", "right": "calendar_busy"}
```

That grant lets every allowed contact query your busy intervals. Delete the grant and the next lookup is refused immediately.

## Missing

| Feature | Current status |
|---|---|
| **Reminders** | No desktop or sound alerts when an event is about to start |
| **Single-occurrence edits** | Repeating series are edited or ended as a whole; individual occurrence exceptions are not yet in the schema |
| Monthly and yearly repeats | Only daily and weekly recurrence rules are supported |
| Daylight saving time | Repeating events and booking hours are anchored in UTC, shifting by one hour across DST transitions |
| Sharing, booking, and remote calendar views | RPC methods exist in `calendar`, `access`, and `people`, but are not yet exposed in `hcal` |
| External calendar sync | No Google Calendar, Outlook, or `.ics` import/export |
| Group-wide calendar events | Planned as `calendar.event` group signals (Chapter 8) |
