"""One window of this repo, used from a test as a person does. For the test_*.py beside it."""
import os, re, subprocess, sys, time
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO.parent / "blood_lib/testing"))
from blood_ui import Ui, Refused

sys.stdout.reconfigure(line_buffering=True)
PICTURES = Path(sys.argv[1]) if len(sys.argv) > 1 else None
RUN = f"{int(time.time()) % 10000:04}{os.getpid() % 1000:03}"     # two tests at the same time have their own


class Window:
    def __init__(self, program, *args, opened_by=None, file=None):
        """`opened_by`: the window that opened this one. It runs already. `file`: a program that is not of this repo."""
        self.program, self.name, self.ui = program, f"{opened_by.name}_{program}" if opened_by else f"test_{program}_{RUN}", Ui()
        self.stopped, self.opened_by = False, opened_by
        if not opened_by: self.do("ui_start", command=[file or str(REPO / "target" / program), *args])

    def do(self, tool, **a): return self.ui(tool, window=self.name, **a)

    def click(self, on, tool="ui_click", **a):
        """On what can be used and is called `on`: exactly so, or else what begins with it, or has it in its name."""
        found = re.findall(r'^(w[0-9a-f]+)\s+(.*?) "(.*?)"(?: = "(.*?)")?', self.do("ui_elements", find=on), re.M)
        use = [f for f in found if f[1] in ("button", "text field", "text area", "switch", "checkbox")] or found
        for fits in (lambda n: n == on, lambda n: n.startswith(on), lambda n: on in n):
            for i, _, name, value in use:
                if fits(value) or fits(name): return self.do(tool, on=i, **a)
        raise AssertionError(f"{self.program}: nothing here is called “{on}”")

    def place(self, on):
        """x, y, width and height of the button that has `on` in its name."""
        for line in self.do("ui_elements", find=on).splitlines():
            m = re.match(r"^w[0-9a-f]+\s+button .* at (-?\d+),(-?\d+) size (\d+)x(\d+)", line)
            if m: return tuple(map(int, m.groups()))
        raise AssertionError(f"{self.program}: no button “{on}”")

    def type(self, text): self.do("ui_type", text=text)
    def key(self, *keys): self.do("ui_key", keys=list(keys))
    def sees(self, text, seconds=8): self.do("ui_wait", find=text, seconds=seconds)
    def gone(self, text, seconds=8): self.do("ui_wait", find=text, seconds=seconds, gone=True)
    def has(self, text): return re.search(r"^w[0-9a-f]+\s", self.do("ui_elements", find=text), re.M) is not None

    def fill(self, field, text):
        self.click(field)
        self.key("ctrl+a")
        self.type(text)

    def picture(self, name):
        if PICTURES and not self.stopped:
            PICTURES.mkdir(parents=True, exist_ok=True)
            time.sleep(0.4)     # what fades in is there then
            (PICTURES / f"{self.program}_{name}.png").write_bytes(self.ui.picture("ui_screenshot", window=self.name))

    def stop(self):
        if self.stopped: return
        self.stopped = True
        # `ui_stop` ends only what `ui_start` started.
        if self.opened_by:
            subprocess.run(["pkill", "-f", "--", f"--debug {self.name}$"])
            for _ in range(50):     # the next one of this name can only be seen when this one is gone
                try: self.do("ui_elements")
                except Refused: break
                time.sleep(0.1)
            return self.ui.__exit__()
        try: self.do("ui_stop")
        except Refused as e: print(f"   {self.name}: {e}")
        self.ui.__exit__()


def run(steps, clean, windows):
    """`clean` runs also when a step went wrong, and all windows are closed. Ends the program."""
    good = False
    try:
        steps()
        good = True
    except Exception as e:
        print(f"WRONG: {e}")
        for w in windows: w.picture("wrong")
    try: clean()
    except Exception as e:
        good = False
        print(f"test_ data of run {RUN} is left: {e}")
    for w in windows: w.stop()
    print("all good" if good else "not good")
    sys.exit(0 if good else 1)
