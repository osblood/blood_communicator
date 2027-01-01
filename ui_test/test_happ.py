#!/usr/bin/env python3
"""The happ `communicator` from its source, in hnav, against the service of this Hero: ui_test/test_happ.py [FOLDER FOR PICTURES]

The other Hero does not exist, and the mails are taken back before they leave. All that is made is taken away again.
"""
import os, time
from datetime import datetime
from service import ours
from window import REPO, RUN, Window, run

HAPP, HNAV = str(REPO / "services/blood_communicator/happs2/communicator"), os.path.expanduser("~/hero/bin/hnav")
ANN, KEY = f"test_ Ann {RUN}", f"{RUN:0>8}".ljust(64, "d")
PLAN = f"test_ plan {RUN}"
windows = []


def theirs():
    """A contact, and its chat."""
    ours("contacts", "contact_set", data={"display_name": ANN, "router_key": KEY, "trust": "allowed"})
    return ours("messages", "conversation_open", contact_sid=contact())["sid"]


def contact(): return next((c["sid"] for c in ours("contacts", "contact_list_full") if c["router_key"] == KEY), None)
def mine(): return [m for m in ours("mail", "mail_list_full") if m["subject"].endswith(PLAN)]


def unsend():
    for m in mine():
        try: ours("mail", "mail_unsend", mail_sid=m["sid"])
        except AssertionError: pass     # a draft, or it left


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
    w.stop()

    print("3. nine o'clock in the calendar is nine o'clock here")
    w = Window("communicator", "--app", HAPP, "--page", "calendar", file=HNAV)
    windows.append(w)
    w.sees("New event")
    w.click("New event")
    w.fill("Design review", PLAN)
    w.click("Save event")
    w.sees("Event saved")
    e = next(e for e in ours("calendar", "event_list_full") if e["title"] == PLAN)
    assert datetime.fromtimestamp(int(e["start_time"])).strftime("%Y-%m-%d %H:%M") == datetime.now().strftime("%Y-%m-%d 09:00"), e["start_time"]
    w.sees(PLAN)
    w.click(PLAN)
    w.sees(datetime.now().strftime("%Y-%m-%d 09:00"))
    assert not w.has("UTC")
    w.picture("3_calendar")


def clean():
    for e in ours("calendar", "event_list_full"):
        if e["title"] == PLAN: ours("calendar", "event_remove", event_sid=e["sid"])
    unsend()
    for m in mine():
        if m["draft"]: ours("mail", "mail_draft_discard", draft_sid=m["sid"])
    if mine():
        keys = list({m["thread_key"] for m in mine()})
        ours("mail", "mail_move", req={"thread_keys": keys, "place": "trash"})
        ours("mail", "mail_erase", thread_keys=keys)
    who = contact()
    for c in ours("messages", "conversation_inbox"):
        if who and c.get("contact_sid") == who: ours("messages", "conversation_erase", conversation_sid=c["sid"])
    if who: ours("contacts", "contact_delete", sid=who)


run(steps, clean, windows)
