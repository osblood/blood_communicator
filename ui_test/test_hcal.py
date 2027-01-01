#!/usr/bin/env python3
"""The calendar through its window, against the service of this Hero: ui_test/test_hcal.py [FOLDER FOR PICTURES]

What it makes is called test_… with the number of this run, in a calendar of its own, and is taken away again.
"""
import re
from window import RUN, Window, run

w, people = Window("hcal"), Window("hcontacts")
WORK, EVE = f"test_ work {RUN}", f"test_ Eve {RUN}"
LUNCH, SPORT, TRIP = f"test_ lunch {RUN}", f"test_ sport {RUN}", f"test_ trip {RUN}"


def column(day):
    """The middle of a day of the week that is shown, 0 is Monday."""
    x, _, wide, _ = w.place("New whole day on " + ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"][day])
    return x + wide / 2


def in_my_calendar():
    """In the form: into the calendar of this test."""
    w.click("In calendar")
    w.click(f"Choose {WORK}")


def steps():
    people.sees("Search contacts")
    people.click("Create contact")
    people.sees("First name")
    people.type(EVE)
    people.click("Save")
    people.sees("Contact saved")

    print("1. a calendar of its own")
    w.sees("My calendars")
    w.click("New calendar")
    w.sees("Name of the calendar")
    w.type(WORK)
    w.click("Color 4")
    w.click("Save")
    w.sees(f"Hide {WORK}")
    # Next week: nothing is over there, and what is there of others is not in the way of the mouse.
    w.key("j")
    # Its Monday: the steps below count from there, on whatever day of the week this runs.
    w.click("Pick " + re.search(r'New whole day on (Mon[^"]*)"', w.do("ui_elements", find="New whole day on Mon"))[1])

    print("2. a press on Wednesday makes an event, with a guest")
    w.do("ui_click", x=column(2), y=500)
    w.sees("New event")
    w.type(LUNCH)
    w.fill("Begins at", "12:30")
    w.sees("13:30")
    in_my_calendar()
    w.click("Add guests")
    w.type(EVE[6:])     # with the number of this run: test_hchat.py makes an Eve too
    w.sees(f"Invite {EVE}")
    w.key("Enter")
    w.sees(f"Take {EVE} out")
    w.fill("Add a place", "At the lake")
    w.picture("2_form")
    w.click("Save")
    w.sees("Event saved")
    w.sees(f"{LUNCH}, Wed")
    w.sees("12:30 – 13:30")

    print("3. it is pulled to Thursday, an hour later, and back with Undo")
    x, y, wide, _ = w.place(f"{LUNCH}, Wed")
    w.do("ui_drag", x=x + 30, y=y + 12, to_x=x + 30 + column(3) - column(2), to_y=y + 12 + 48)
    w.sees("Event moved")
    w.sees(f"{LUNCH}, Thu")
    w.sees("13:30 – 14:30")
    w.click("Undo")
    w.sees(f"{LUNCH}, Wed")

    print("4. one that repeats, and a whole day")
    w.key("c")
    w.sees("New event")
    w.type(SPORT)
    w.fill("Begins at", "9")
    in_my_calendar()
    w.click("Repeats")
    w.click("Choose Every weekday")
    w.click("Save")
    w.sees("Event saved")
    w.sees(f"{SPORT}, Fri")
    w.click("New whole day on Sat")
    w.sees("New event")
    w.type(TRIP)
    in_my_calendar()
    w.click("Save")
    w.sees(f"{TRIP}, Sat")
    w.picture("4_week")

    print("5. the event itself, the month, the list and a search")
    w.click(f"{LUNCH}, Wed")
    w.sees("At the lake")
    w.sees("Not on a Hero, so not asked")
    w.picture("5_event")
    w.key("Escape")
    w.gone("At the lake, ", 2)
    w.key("m")
    w.sees(LUNCH)
    w.picture("5_month")
    w.key("a")
    w.sees(LUNCH)
    w.picture("5_schedule")
    w.click("Search events")
    w.type(f"{RUN} eve lunch")
    w.key("Enter")
    w.sees(LUNCH)
    w.gone(SPORT)
    w.click("Clear the search")

    print("6. from Thursday on it repeats no more")
    w.sees(f"{SPORT}, Thu")
    w.click(f"{SPORT}, Thu")
    w.click("Delete event")
    w.sees("This event repeats")
    w.picture("6_delete")
    w.click("This and all after it")
    w.gone(f"{SPORT}, Thu")
    w.sees(f"{SPORT}, Wed")
    w.click("Dark")
    w.picture("6_dark")
    w.key("d")
    w.picture("6_day")


def clean():
    print("7. all of it goes away again")
    for _ in range(3): w.key("Escape")
    if w.has("Clear the search"): w.click("Clear the search")
    w.click("Search events")
    w.type(RUN)
    w.key("Enter")
    for name in (LUNCH, SPORT, TRIP):
        try: w.sees(f"{name}, ", 3)
        except Exception: continue      # it was not made
        w.click(f"{name}, ")
        w.click("Delete event")
        if w.has("All of them"): w.click("All of them")
        w.gone(f"{name}, ")
    w.click("Clear the search")
    if w.has(f"Hide {WORK}"):
        w.click(f"Hide {WORK}", "ui_hover")
        w.click(f"Change {WORK}")
        w.click("Delete this calendar")
        w.gone(f"Hide {WORK}")
    for _ in range(2): people.key("Escape")
    people.click("Contacts")
    if people.has(f"Show {EVE}"):
        people.click(f"Show {EVE}")
        people.click("Delete")
        people.gone(f"Show {EVE}")
        people.click("Trash")
        people.click(f"Show {EVE}")
        people.click("Delete for ever")
        people.gone(f"Show {EVE}")


run(steps, clean, [w, people])
