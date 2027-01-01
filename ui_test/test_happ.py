#!/usr/bin/env python3
"""The happ `communicator` from its source, in hnav, against the service of this Hero: ui_test/test_happ.py [FOLDER FOR PICTURES]

The other Hero does not exist, and the mails are taken back before they leave. All that is made is taken away again.
"""
import os, time
from datetime import datetime, timedelta
from service import ours
from window import REPO, RUN, Window, run

HAPP, HNAV = str(REPO / "services/blood_communicator/happs2/communicator"), os.path.expanduser("~/hero/bin/hnav")
ANN, KEY = f"test_ Ann {RUN}", f"{RUN:0>8}".ljust(64, "d")
PLAN = f"test_ plan {RUN}"
BOB = f"test_ Bob {RUN}"     # on no Hero
windows = []


def theirs():
    """Two contacts, each with a chat. That of Ann."""
    ours("contacts", "contact_set", data={"display_name": BOB, "router_key": "", "trust": "allowed"})
    ours("messages", "conversation_open", contact_sid=contact(BOB))
    ours("contacts", "contact_set", data={"display_name": ANN, "router_key": KEY, "trust": "allowed"})
    return ours("messages", "conversation_open", contact_sid=contact())["sid"]


def contact(name=ANN): return next((c["sid"] for c in ours("contacts", "contact_list_full") if c["display_name"] == name), None)
def mine(): return [m for m in ours("mail", "mail_list_full") if m["subject"].endswith(PLAN)]


def unsend():
    for m in mine():
        try: ours("mail", "mail_unsend", mail_sid=m["sid"])
        except AssertionError: pass     # a draft, or it left


def clock_change():
    """The first day from now on which the clock of this computer is set, or None."""
    ahead = lambda d: d.astimezone().utcoffset()
    noon = datetime.now().replace(hour=12, minute=0, second=0, microsecond=0)
    return next((d for d in (noon + timedelta(days=n) for n in range(2, 366)) if ahead(d) != ahead(d - timedelta(days=1))), None)


def plan(w, title, date):
    """A new event at nine, on this date, or on that of the page."""
    w.click("New event")
    w.fill("Design review", title)
    if date: w.fill("2026-12-31", date)
    w.click("Save event")
    w.sees("Event saved")
    return datetime.fromtimestamp(int(next(e for e in ours("calendar", "event_list_full") if e["title"] == title)["start_time"])).strftime("%Y-%m-%d %H:%M")


def steps():
    chat = theirs()
    print("1. a reply has a receiver: after a mail of our own those it went to")
    mail = Window("communicator", "--app", HAPP, "--page", "mail", file=HNAV)
    windows.append(mail)
    mail.sees("Compose")
    first = ours("mail", "mail_draft_save", req={"draft_sid": "", "answer_to_sid": "", "to": [{"name": ANN, "router_key": KEY}], "cc": [], "bcc": [], "subject": PLAN, "text": "test_"})
    ours("mail", "mail_send", draft_sid=first["sid"])
    mail.click("sent")
    mail.sees(PLAN)
    mail.click(PLAN)
    mail.fill("Write a reply...", "test_ yes")
    mail.click("Reply")
    for _ in range(40):
        sent = [m for m in mine() if not m["draft"] and m["sid"] != first["sid"]]
        if sent: break
        time.sleep(0.1)
    assert sent, "the reply was not sent"
    unsend()
    assert [p["router_key"] for p in sent[0]["to"]] == [KEY], sent[0]["to"]
    mail.picture("1_mail")
    mail.stop()

    print("2. a new message shows by itself")
    w = Window("communicator", "--app", HAPP, file=HNAV)
    windows.append(w)
    w.sees(ANN)
    w.click(ANN)
    w.sees("No messages yet")
    time.sleep(5)
    ours("messages", "message_send", req={"contact_sid": "", "conversation_sid": chat, "text": f"test_ hello {RUN}", "reply_to_sid": None})
    w.sees(f"test_ hello {RUN}", 12)
    w.picture("2_chat")

    print("3. what is typed is not lost, and does not go to another: it asks first")
    w.fill("Write a message...", "test_ not yet")
    w.click(BOB)
    w.sees("The message is not sent")
    w.picture("3_asks")
    w.click("Cancel")
    w.gone("The message is not sent")
    assert w.has("test_ not yet")
    w.click("Mail")
    w.sees("The message is not sent")
    w.click("Cancel")
    w.click("Send")
    for _ in range(40):
        if any(m["text"] == "test_ not yet" for m in ours("messages", "message_list_full")): break
        time.sleep(0.1)
    else: raise AssertionError("the message was not sent")

    print("4. who is on no Hero can not be written to, and it says so")
    w.click(BOB)
    w.sees("This contact has no Hero key")
    w.fill("Write a message...", "test_ nobody hears")
    w.key("enter")
    w.click("New DM")
    w.sees("New direct message")
    w.picture("4_no_key")
    time.sleep(0.5)
    assert not any(m["text"] == "test_ nobody hears" for m in ours("messages", "message_list_full"))
    w.stop()
    w = Window("communicator", "--app", HAPP, "--page", "contacts", file=HNAV)
    windows.append(w)
    w.sees(BOB)
    w.click(BOB)
    w.sees("No Hero key")
    w.click("Message")
    time.sleep(0.5)
    assert w.has("No Hero key")
    w.stop()

    print("5. a mail that is not sent asks before it goes")
    w = Window("communicator", "--app", HAPP, "--page", "mail", file=HNAV)
    windows.append(w)
    w.sees("Compose")
    w.click("Compose")
    w.fill("Write your message...", "test_ letter")
    w.click("Cancel")
    w.sees("The mail is not sent")
    w.picture("5_mail")
    w.click("Leave")
    w.gone("Recipient name")
    w.click("Compose")
    w.fill("64 hex chars", KEY)
    w.fill("Hello", f"test_ new {PLAN}")
    w.fill("Write your message...", "test_ letter")
    w.click("Send")
    w.sees("Mail queued to send")
    unsend()
    assert not w.has("Recipient name") and not w.has("The mail is not sent")
    w.stop()

    print("6. nine o'clock in the calendar is nine o'clock here")
    w = Window("communicator", "--app", HAPP, "--page", "calendar", file=HNAV)
    windows.append(w)
    w.sees("New event")
    w.click("New event")
    w.fill("Design review", PLAN)
    w.click("Cancel")
    w.sees("The event is not saved")
    w.click("Leave")
    w.gone("Save event")
    assert (got := plan(w, PLAN, "")) == datetime.now().strftime("%Y-%m-%d 09:00"), got
    w.sees(PLAN)
    w.click(PLAN)
    w.sees(datetime.now().strftime("%Y-%m-%d 09:00"))
    assert not w.has("UTC")
    w.picture("6_calendar")
    w.stop()

    change = clock_change()
    if not change: return print("   the clock of this computer is never set: nothing to look at")
    print(f"7. and it stays nine o'clock when the clock is set, on {change:%d %B}")
    for at, when in (("before", change - timedelta(days=1)), ("after", change)):
        date, title = when.strftime("%Y-%m-%d"), f"{PLAN} {at}"
        w = Window("communicator", "--app", HAPP, "--page", f"calendar?anchor={date}", file=HNAV)
        windows.append(w)
        w.sees("New event")
        assert (got := plan(w, title, date)) == f"{date} 09:00", got
        w.sees(title)
        w.click(title)
        w.sees(f"{date} 09:00")
        w.picture(f"7_{at}")
        w.stop()


def clean():
    for e in ours("calendar", "event_list_full"):
        if e["title"].startswith(PLAN): ours("calendar", "event_remove", event_sid=e["sid"])
    unsend()
    for m in mine():
        if m["draft"]: ours("mail", "mail_draft_discard", draft_sid=m["sid"])
    if mine():
        keys = list({m["thread_key"] for m in mine()})
        ours("mail", "mail_move", req={"thread_keys": keys, "place": "trash"})
        ours("mail", "mail_erase", thread_keys=keys)
    for who in filter(None, map(contact, (ANN, BOB))):
        for c in ours("messages", "conversation_inbox"):
            if c.get("contact_sid") == who: ours("messages", "conversation_erase", conversation_sid=c["sid"])
        ours("contacts", "contact_delete", sid=who)


run(steps, clean, windows)
