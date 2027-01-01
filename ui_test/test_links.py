#!/usr/bin/env python3
"""How the four windows open each other, and for which Hero: ui_test/test_links.py [FOLDER FOR PICTURES]

Against the service of this Hero. The contact is a Hero that does not exist: nobody gets anything. All of it is taken away again.
"""
import subprocess, time
from service import ours
from window import REPO, RUN, Refused, Window, run

ANN, CAR = f"test_ Ann {RUN}", f"test_ Car {RUN}"
KEY = f"{RUN:0>8}".ljust(64, "c")
PROGRAMS = ("hmail", "hchat", "hcal", "hcontacts")
w = Window("hcontacts", "--hero", "local", "--dark", "--accent", "#7C3AED")
opened = []


def contact(name): return next((c for c in ours("contacts", "contact_list_full") if c["display_name"] == name), None)


def until(what, why):
    for _ in range(40):
        if what(): return
        time.sleep(0.2)
    raise AssertionError(why)


def steps():
    ours("contacts", "contact_set", data={"display_name": ANN, "router_key": KEY, "trust": "unknown"})
    print("1. a Hero that is not known gives no window, and says so")
    for p in PROGRAMS:
        for hero in ("test_nobody", "Not/Good", ""):
            r = subprocess.run([REPO / "target" / p, "--hero", hero, "--debug", f"test_never_{RUN}"], capture_output=True, text=True, timeout=20)
            assert r.returncode == 1 and p in r.stderr and (hero in r.stderr), (p, hero, r)

    print("2. the whole key, and let in and blocked without asking")
    w.sees(f"Show {ANN}")     # the window looks for what is new every 0.7 seconds
    w.click(f"Show {ANN}")
    w.sees(f"Key {KEY}")
    w.click("Let in")
    until(lambda: contact(ANN)["trust"] == "allowed", "not let in")
    w.picture("2_contact")
    w.sees("May write and invite")
    w.click("Block")
    until(lambda: contact(ANN)["trust"] == "blocked", "not blocked")
    w.sees("Blocked")
    w.click("Let in")
    until(lambda: contact(ANN)["trust"] == "allowed", "not let in again")

    print("3. the other programs, out of sight as this one")
    for p, name, sign in (("hmail", "Mail", "Compose"), ("hcal", "Calendar", "My calendars"), ("hchat", "Chat", "Search")):
        w.click(f"Open {name}")
        o = Window(p, opened_by=w)
        opened.append(o)
        until(lambda: answers(o), f"{p} did not open")
        o.sees(sign)
        o.sees("Open Contacts")
        o.picture("3_opened")
        o.stop()

    print("4. a new contact is let in at once, and a search only among those with a star")
    w.key("Escape")
    w.click("Create contact")
    w.sees("First name")
    w.type(CAR)
    w.click("Let them in at once")
    w.picture("4_form")
    w.click("Save")
    w.sees("Contact saved")
    assert contact(CAR)["trust"] == "allowed"
    w.click(f"Give {CAR} a star")
    w.key("Escape")
    w.click("Search contacts")
    w.type(RUN)
    w.sees(f"Show {ANN}")
    w.click("Only with a star")
    w.gone(f"Show {ANN}")
    w.sees(f"Show {CAR}")
    w.picture("4_starred")

    print("5. Message opens hchat with that chat, and reading can be kept quiet")
    w.click("Clear the search")
    w.click(f"Show {ANN}")
    w.click("Message")
    chat = Window("hchat", opened_by=w)
    opened.append(chat)
    until(lambda: answers(chat), "hchat did not open")
    chat.sees(ANN)
    chat.sees("on another Hero")      # in the head: this chat is open
    chat.click("They see that you read")
    chat.sees("They do not see that you read")
    chat.picture("5_chat")


def answers(window):
    try: window.do("ui_elements")
    except Refused: return False
    return True


def clean():
    for c in ours("contacts", "contact_list_full"):
        if c["display_name"] not in (ANN, CAR): continue
        for chat in ours("messages", "conversation_inbox"):
            if chat.get("contact_sid") == c["sid"]: ours("messages", "conversation_erase", conversation_sid=chat["sid"])
        ours("contacts", "contact_delete", sid=c["sid"])
    for o in opened: o.stop()


run(steps, clean, [w])
