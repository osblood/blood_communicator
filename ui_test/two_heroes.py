#!/usr/bin/env python3
"""Two people on two Heroes write to each other, each in their own windows: blood_mail and blood_chat.

    ui_test/two_heroes.py [FOLDER FOR PICTURES]
    ui_test/two_heroes.py --clean                 only takes away what an earlier run left, with the whole chat of the two

One is the Hero of this account, the other that of root on the same machine; blood_communicator runs on both, and each
router lets the key of the other in to its domain `guest` (README, "Two Heroes"). All goes through the windows and through
both routers, as in real life. What is made is called test_…, and is taken away again. What stays is that they know each
other, as “Builder” and “Root”. It does not start when the two have a chat already: at the end it erases that chat.
"""
import os, re, subprocess, sys, time
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO.parent / "blood_lib/testing"))
from blood_ui import Ui, Refused

sys.stdout.reconfigure(line_buffering=True)
CLEAN = "--clean" in sys.argv
PICTURES = Path(sys.argv[1]) if len(sys.argv) > 1 and not CLEAN else None
ROOT = ["sudo", "-n", "env", "HOME=/root", "PATH=/root/hero/bin:/usr/bin:/bin"]
RUN = str(int(time.time()))[-6:]


class Side:
    """One person: their name, and the window they look at."""
    def __init__(self, name, before=(), program=os.path.expanduser("~/hero/bin/blood_communicator")):
        self.name, self.ui, self.open, self.server = name, Ui(before), [], [*before, program]

    def service(self, what): subprocess.run([*self.server, what], check=True, capture_output=True, timeout=20)

    def start(self, program):
        self.window = f"test_{program}"
        try: self.ui("ui_stop", window=self.window)
        except Refused: pass
        self.ui("ui_start", window=self.window, command=[str(REPO / "target" / f"blood_{program}")])
        self.open.append(self.window)

    def look(self, program): self.window = f"test_{program}"
    def do(self, tool, **a): return self.ui(tool, window=self.window, **a)
    def click(self, on, tool="ui_click"):
        """On what can be used and is called `on`: exactly so, or else what begins with it, or has it in its name."""
        found = re.findall(r'^(w[0-9a-f]+)\s+(.*?) "(.*?)"(?: = "(.*?)")?', self.do("ui_elements", find=on), re.M)
        use = [f for f in found if f[1] in ("button", "text field", "text area", "switch", "checkbox")] or found
        for fits in (lambda n: n == on, lambda n: n.startswith(on), lambda n: on in n):
            for i, _, name, value in use:
                if fits(value) or fits(name): return self.do(tool, on=i)
        raise AssertionError(f"{self.name}, {self.window}: nothing here is called “{on}”")
    def hover(self, on):
        """Over the last that shows `on`: a message stands in the list of chats too, before it."""
        self.do("ui_hover", on=re.findall(r'^(w[0-9a-f]+)\s+text "', self.do("ui_elements", find=on), re.M)[-1])
    def type(self, text): self.do("ui_type", text=text)
    def key(self, *keys): self.do("ui_key", keys=list(keys))
    def sees(self, text, seconds=12): self.do("ui_wait", find=text, seconds=seconds)
    def gone(self, text, seconds=12): self.do("ui_wait", find=text, seconds=seconds, gone=True)
    def has(self, text): return re.search(r"^w[0-9a-f]+\s", self.do("ui_elements", find=text), re.M) is not None

    def fill(self, field, text):
        self.click(field)
        self.key("ctrl+a")
        self.type(text)

    def picture(self, name):
        if PICTURES:
            PICTURES.mkdir(parents=True, exist_ok=True)
            (PICTURES / f"{name}_{self.name}.png").write_bytes(self.ui.picture("ui_screenshot", window=self.window))

    def stop(self):
        for w in self.open:
            try: self.ui("ui_stop", window=w)
            except Refused as e: print(f"   {w}: {e}")
        self.ui.__exit__()


def key_of(side):
    side.click("People")
    side.sees("Your key, for those")
    found = re.search(r"\b[0-9a-f]{64}\b", side.do("ui_elements", find="Your key"))
    side.key("Escape")
    assert found, "the window does not show our key"
    return found[0]


def meet(a, b):
    print("1. they give their names, and let each other in")
    for s in (a, b):
        s.click("People")
        s.sees("Your key, for those")
        s.fill("Your name, as others see it", s.name)
        s.click("Save")
        s.key("Escape")
    ka, kb = key_of(a), key_of(b)
    assert ka != kb
    for me, other, key in ((a, b, kb), (b, a, ka)):
        me.click("People")
        me.fill("Their name", other.name)
        me.fill("The key of their Hero", key)
        me.fill("A word to them", f"It is me, {me.name}")
        me.click("Ask")
        me.key("Escape")
    for s in (a, b):
        # Who asked the other first was already let in by their question.
        s.click("People")
        try: s.sees("They ask to be let in", 4); s.picture("1_asked"); s.click("Accept")
        except Refused: pass
        s.key("Escape")


def mail(a, b):
    subject = f"test_ lunch {RUN}"
    print("2. a mail goes over, with a draft that is saved and an Undo")
    a.key("c")
    a.sees("New message")
    a.type(b.name[:4])
    a.sees(f"Write to {b.name}")
    a.key("Enter")
    a.sees(f"Take {b.name} out")
    a.click("Subject")
    a.type(subject)
    a.click("Write your mail")
    a.type("Shall we eat on Friday?\nAt noon, at the lake.")
    a.sees("Draft saved")
    a.picture("2_compose")
    a.click("Send")
    a.sees("Message sent")
    a.click("Undo")
    a.sees("Discard this draft")
    a.key("ctrl+Enter")
    a.sees("Message sent")
    a.gone("Message sent", 8)     # and with it the Undo: the mail has left
    b.sees(subject, 25)
    b.picture("2_inbox")

    print("3. it is read, answered in the thread, and the answer comes back")
    b.click(subject)
    b.sees("At noon, at the lake")
    b.key("r")
    b.sees("Discard this draft")
    b.type("Yes, gladly!")
    b.picture("3_reply")
    b.key("ctrl+Enter")
    b.sees("Message sent")
    a.sees("Yes, gladly!", 25)
    a.picture("3_inbox")
    a.click(subject)
    a.sees("Delivered")
    a.picture("3_thread")

    print("4. star, label, archive, search, trash and back")
    a.key("Escape")
    a.click("Give it a star")
    a.click("Starred")
    a.sees(subject)
    a.click("Inbox")
    a.key("x")
    a.sees("1 selected")
    a.click("Archive")
    a.sees("Conversation archived")
    a.gone(subject)
    a.click("All mail")
    a.sees(subject)
    a.click("Search mail")
    a.type(f"from:{b.name} gladly")
    a.key("Enter")
    a.sees("Results for")
    a.sees(subject)
    a.picture("4_search")
    a.click("Clear the search")


def chat(a, b):
    one, two = f"test_ hello {RUN}", f"test_ hi yourself {RUN}"
    print("5. a message goes over, is read there, and shows two ticks here")
    a.click(f"Write to {b.name}" if a.has(f"Write to {b.name}") else f"Chat with {b.name}")
    a.sees("Write a message")
    a.click("Write a message")
    a.type(one)
    a.key("Enter")
    a.sees("Delivered", 20)
    b.sees(one, 20)
    b.sees("unread")
    b.picture("5_unread")
    b.click(f"Chat with {a.name}")
    b.sees("Write a message")
    a.sees("Read", 20)

    print("6. an answer to it, a second line, a change, and one taken back")
    b.hover(one)
    b.click("Reply")
    b.sees(f"Reply to {a.name}")
    b.type(two)
    b.key("shift+Enter")
    b.type("on two lines")
    b.key("Enter")
    a.sees("on two lines", 20)
    a.type("test_ wrogn")
    a.key("Enter")
    b.sees("test_ wrogn", 20)
    a.key("Up")
    a.sees("Edit message")
    a.key("ctrl+a")
    a.type("test_ right")
    a.key("Enter")
    b.sees("test_ right", 20)
    b.sees("edited")
    a.hover("test_ right")
    a.click("Delete for everyone")
    b.sees("Message deleted", 20)
    b.gone("test_ right")
    a.picture("6_chat")
    b.picture("6_chat")

    print("7. a group")
    group = f"test_ club {RUN}"
    a.click("New group")
    a.click("Name of the group")
    a.type(group)
    a.click(f"Choose {b.name}")
    a.click("Create")
    a.sees("2 members")
    a.click("Write a message")
    a.type("Welcome all")
    a.key("Enter")
    b.sees(group, 20)
    b.click(f"Chat with {group}")
    b.sees("Welcome all")
    b.click("Write a message")
    b.type("Thank you")
    b.key("Enter")
    a.sees("Thank you", 20)
    a.picture("7_group")


def away(a, b):
    print("8. the other Hero is off: a mail and a message wait, and arrive when it is back")
    late, word = f"test_ late {RUN}", f"test_ are you there {RUN}"
    b.service("--stop")
    try:
        a.look("chat")
        a.click(f"Chat with {b.name}")
        a.click("Write a message")
        a.type(word)
        a.key("Enter")
        a.sees("On its way")
        a.look("mail")
        a.key("Escape")
        a.key("c")
        a.sees("New message")
        a.type(b.name[:4])
        a.sees(b.name)
        a.key("Enter")
        a.click("Subject")
        a.type(late)
        a.key("ctrl+Enter")
        a.sees("Message sent")
        b.look("chat")
        b.sees("Connecting")
        time.sleep(7)       # the mail leaves after five seconds, and finds nobody
        assert not b.has(word), "it arrived at a Hero that is off"
        b.picture("8_off")
    finally: b.service("--start")
    b.gone("Connecting", 20)
    b.sees(word, 60)
    b.look("mail")
    b.click("Inbox")
    b.sees(late, 60)
    b.picture("8_back")


def clean(a, b):
    print("9. all of it goes away again")
    for s in (a, b):
        s.look("chat")
        while (left := re.search(r"Chat with (test_ club \d+)", s.do("ui_elements", find="Chat with test_ club"))):
            s.click(left[0]); s.click("More"); s.click("Delete chat"); s.gone(left[0])
        other = b if s is a else a
        if s.has(f"Chat with {other.name}"):
            s.click(f"Chat with {other.name}"); s.click("More"); s.click("Delete chat"); s.gone(f"Chat with {other.name}")
        s.look("mail")
        s.click("Search mail")
        s.key("ctrl+a")
        s.type("subject:test_ in:anywhere")
        s.key("Enter")
        s.sees("Results for")
        time.sleep(1)
        if s.has("Nothing was found"): continue
        s.click("Select all"); s.click("Delete"); s.sees("moved to the trash")
        s.click("Trash"); s.sees("test_"); s.click("Select all"); s.click("Delete for ever"); s.sees("deleted for ever")


a, b = Side("Builder"), Side("Root", ROOT, "/root/hero/bin/blood_communicator")
good = False
try:
    for s in (a, b): s.start("mail"); s.start("chat"); s.look("mail"); s.sees("Compose")
    if CLEAN:
        time.sleep(2)
        clean(a, b)
        a.stop(); b.stop()
        os._exit(0)
    time.sleep(1)
    for s, other in ((a, b), (b, a)):
        s.look("chat")
        if s.has(f"Chat with {other.name}"):
            print(f"{s.name} has a chat with {other.name} already, and this test would erase it. See --clean")
            a.stop(); b.stop()
            os._exit(1)
        s.look("mail")
    meet(a, b)
    mail(a, b)
    a.look("chat"); b.look("chat")
    chat(a, b)
    away(a, b)
    clean(a, b)
    good = True
    print("all good")
except (Refused, AssertionError) as e:
    print(f"WRONG: {e}")
    a.picture("wrong"); b.picture("wrong")
    # The next run must not meet what this one left. New windows, because these may be anywhere.
    try:
        for s in (a, b):
            for w in ("mail", "chat"): s.start(w)
        time.sleep(2)
        clean(a, b)
    except (Refused, AssertionError) as e2: print(f"and test_ data is left: {e2}")
finally:
    a.stop(); b.stop()
sys.exit(0 if good else 1)
