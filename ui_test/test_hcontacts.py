#!/usr/bin/env python3
"""The address book through its window, against the service of this Hero: ui_test/test_hcontacts.py [FOLDER FOR PICTURES]

What it makes is called test_… with the number of this run, and is taken away again. Nothing else is touched.
"""
import re
from window import RUN, Window, run

w = Window("hcontacts")
ANN, BOB, CLUB = f"test_ Ann {RUN}", f"test_ Bob {RUN}", f"test_ club {RUN}"


def steps():
    w.sees("Search contacts")
    print("1. a contact is made, and what is wrong is said")
    w.click("Create contact")
    w.sees("First name")
    w.click("Save")
    w.sees("Give a name or an email address")
    w.fill("First name", ANN)
    w.fill("Company", "Lake Tours")
    w.fill("Job title", "Guide")
    w.fill("Email", "ann@example.org")
    w.fill("Kind, as work", "work")
    w.click("Add email")
    w.fill("Phone", "+32 470 12 34 56")
    w.fill("Birthday", "1990-12-31")
    w.picture("1_form")
    w.click("Save")
    w.sees("Contact saved")
    w.sees("31 December 1990")
    w.sees("ann@example.org")
    w.picture("1_contact")

    print("2. it is changed, and gets a star and a label")
    w.click("Edit")
    w.sees("Edit contact")
    w.fill("City", "Ghent")
    w.key("ctrl+Enter")
    w.sees("Ghent")
    w.click(f"Give {ANN} a star")
    w.sees(f"Take the star of {ANN} away")
    w.click("New label")
    w.sees("Name of the label")
    w.type(CLUB)
    w.key("Enter")
    w.sees(CLUB)
    w.key("Escape")
    w.click(CLUB)
    w.sees(f"Show {ANN}")

    print("3. a second one, found by a part of the phone number")
    w.key("c")
    w.sees("First name")
    w.type(BOB)
    w.fill("Phone", f"0499 {RUN}")
    w.click("Save")
    w.sees("Contact saved")
    w.key("Escape")
    w.click("Contacts")
    w.sees(f"Show {ANN}")
    w.sees(f"Show {BOB}")
    w.picture("3_list")
    w.click("Search contacts")
    w.type(f"0499{RUN}")
    w.sees(f"Show {BOB}")
    w.gone(f"Show {ANN}")
    w.click("Clear the search")

    print("4. to the trash, back with Undo, and dark")
    w.click(f"Show {BOB}")
    w.click("Delete")
    w.sees("moved to the trash")
    w.gone(f"Show {BOB}")
    w.click("Undo")
    w.sees(f"Show {BOB}")
    w.click("Dark")
    w.picture("4_dark")


def clean():
    print("5. all of it goes away again")
    for _ in range(3): w.key("Escape")
    if w.has("Clear the search"): w.click("Clear the search")
    w.click("Contacts")
    for name in (ANN, BOB):
        if w.has(f"Show {name}"):
            w.click(f"Show {name}")
            w.click("Delete")
            w.gone(f"Show {name}")
    w.click("Trash")
    for name in (ANN, BOB):
        if w.has(f"Show {name}"):
            w.click(f"Show {name}")
            w.click("Delete for ever")
            w.gone(f"Show {name}")
    if w.has(CLUB):
        w.click(CLUB)
        w.click("Change this label")
        w.click("Delete")
        w.click("Really delete")
        w.gone(CLUB)
    assert not w.has(RUN), "something of this run is still shown"


run(steps, clean, [w])
