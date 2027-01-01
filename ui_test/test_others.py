#!/usr/bin/env python3
"""What others send, in the windows: ui_test/test_others.py [FOLDER FOR PICTURES]

The other Hero does not exist: target/as_hero says to our own server what it would. Nothing leaves. All of it is taken away again.
"""
import subprocess, time
from service import ours, router
from window import REPO, RUN, Window, run

ANN, KEY = f"test_ Ann {RUN}", f"{RUN:0>8}".ljust(64, "a")
NOBODY, BOB, THREAD = f"{RUN:0>8}".ljust(64, "b"), f"test_ Bob {RUN}", f"{RUN:0>8}".ljust(32, "a")
HELLO, PLAN = f"test_ hello {RUN}", f"test_ plan {RUN}"
windows = []


def says(no, *words):
    r = subprocess.run([REPO / "target/as_hero", KEY, f"{no:04}", *map(str, words)], capture_output=True, text=True, timeout=20)
    assert r.returncode == 0, r.stderr


def opens(program, *args):
    windows.append(Window(program, *args))
    return windows[-1]


def chat(): return next((c for c in ours("messages", "conversation_inbox") if c.get("contact_sid") == contact()), None)
def contact(): return next((c["sid"] for c in ours("contacts", "contact_list_full") if c["router_key"] == KEY), None)


def steps():
    ours("contacts", "contact_set", data={"display_name": ANN, "router_key": KEY, "trust": "unknown"})
    ours("contacts", "contact_trust_set", req={"contact_sid": contact(), "trust": "allowed"})
    print("1. a message is read without telling, until it is said")
    says(1, "message", HELLO)
    w = opens("hchat")
    w.sees(f"Chat with {ANN}")
    w.click("They see that you read")
    w.click(f"Chat with {ANN}")
    w.sees(HELLO)
    w.sees("Mark as read")
    time.sleep(2)
    c = chat()
    assert c["unread"] == 1 and int(c["read_at"]) == 0, c
    w.picture("1_quiet")
    says(2, "message", HELLO + " again")
    w.sees(HELLO + " again")
    assert chat()["unread"] == 2
    w.click("Mark as read")
    w.gone("Mark as read")
    assert chat()["unread"] == 0 and int(chat()["read_at"]) > 0
    w.stop()

    print("2. the chat that is asked for opens, and then it is read")
    says(3, "message", HELLO + " third")
    w = opens("hchat", "--chat", chat()["sid"])
    w.sees(HELLO + " third")
    w.sees("on another Hero")
    time.sleep(1)
    assert chat()["unread"] == 0
    w.stop()
    w = opens("hchat", "--chat", "zzzz")
    w.sees("There is no chat zzzz here")
    w.stop()

    print("3. a mail to somebody without a name shows the key, and one by key gets the name that is typed")
    says(4, "mail", THREAD, NOBODY, PLAN)
    w = opens("hmail")
    w.sees(PLAN)
    w.click(PLAN)
    w.sees(f"Hero {NOBODY[:8]}")
    w.picture("3_mail")
    w.key("Escape")
    w.click("Compose")
    w.sees("Subject")
    w.type(NOBODY)
    w.sees("What they are called")
    w.fill("What they are called", BOB)
    w.picture("3_name")
    w.click("Add this Hero")
    w.sees(BOB)
    w.fill("Subject", PLAN + " too")
    for _ in range(30):
        mine = [m for m in ours("mail", "mail_list_full") if m["draft"] and m["subject"] == PLAN + " too"]
        if mine: break
        time.sleep(0.2)
    assert mine and mine[0]["to"] == [{"name": BOB, "router_key": NOBODY}], mine
    w.stop()


def clean():
    for m in ours("mail", "mail_list_full"):
        if PLAN in m["subject"] and m["draft"]: ours("mail", "mail_draft_discard", draft_sid=m["sid"])
    if any(m["thread_key"] == THREAD for m in ours("mail", "mail_list_full")):
        ours("mail", "mail_move", req={"thread_keys": [THREAD], "place": "trash"})
        ours("mail", "mail_erase", thread_keys=[THREAD])
    if contact():
        if chat(): ours("messages", "conversation_erase", conversation_sid=chat()["sid"])
        ours("contacts", "contact_delete", sid=contact())
    for r in router("remote_router_list_full"):
        if r["pubkey"] == KEY: router("remote_router_delete", sid=r["sid"])


run(steps, clean, windows)
