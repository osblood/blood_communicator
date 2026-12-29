#!/usr/bin/env python3
"""The members of a group in hchat, against the service of this Hero: ui_test/test_hchat.py [FOLDER FOR PICTURES]

The two others in the group are Heroes that do not exist. The contacts, the group and what the router was told of them
are taken away again.
"""
import json, os, socket, sys
from pathlib import Path
from window import RUN, Window, run

ROUTER = Path(os.environ.get("PATH_SOCKETS", Path.home() / "hero/var/sockets")) / "local/hero_router/rpc.sock"
EVE, BOX, CLUB = f"test_ Eve {RUN}", f"test_ Box {RUN}", f"test_ club {RUN}"
KEYS = {EVE: f"{RUN:0>8}".ljust(64, "e"), BOX: f"{RUN:0>8}".ljust(64, "b")}


def ask(path, method, **params):
    """As the owner: JSON through hero_router."""
    with socket.socket(socket.AF_UNIX) as s:
        s.settimeout(20)
        s.connect(str(ROUTER))
        body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode()
        s.sendall(f"POST /{path}/rpc HTTP/1.0\r\nHost: x\r\nContent-Type: application/json\r\nContent-Length: {len(body)}\r\n\r\n".encode() + body)
        rest = s.makefile("rb").read().partition(b"\r\n\r\n")[2]
    got = json.loads(rest)
    if "error" in got: raise AssertionError(f"{method}: {got['error']['message']}")
    return got["result"]


def ours(domain, method, **params): return ask(f"local/blood_communicator/api/{domain}", method, **params)
def router(method, **params): return ask("api/remoting", method, **params)


# Before the window opens: it shows them from the start.
for name, key in KEYS.items():
    # Nobody answers there, and the contact is made all the same.
    try: ours("people", "person_ask", req={"router_key": key, "user_key": "", "name": name, "note": ""})
    except AssertionError: pass
w = Window("hchat")


def steps():
    print("1. a group with two others")
    for name in KEYS: w.sees(name, 20)
    w.click("New group")
    w.click("Name of the group")
    w.type(CLUB)
    for name in KEYS:
        w.sees(f"Choose {name}")
        w.click(f"Choose {name}")
    w.picture("1_new")
    w.click("Create")
    w.sees("3 members")

    print("2. one of them only keeps copies, and then cannot be administrator")
    w.click("More")
    w.sees("Leave group")
    w.click("Members")
    w.sees(f"{BOX} only keeps copies")
    w.click(f"{BOX} only keeps copies")
    w.sees("only keeps copies")
    w.sees(f"{BOX} is a member like any other")
    assert not w.has(f"Make {BOX} administrator") and w.has(f"Make {EVE} administrator")
    w.picture("2_keeper")

    print("3. the other becomes administrator, and is none again")
    w.click(f"Make {EVE} administrator")
    w.sees(f"{EVE} is no administrator any more")
    assert not w.has(f"{EVE} only keeps copies")
    w.picture("3_admin")
    w.click(f"{EVE} is no administrator any more")
    w.sees(f"Make {EVE} administrator")

    print("4. the one that kept copies is a member again")
    w.click(f"{BOX} is a member like any other")
    w.sees(f"Make {BOX} administrator")

    print("5. an administrator links and unlinks a shared Foundry repo")
    w.fill("Resource label", "Team Docs")
    w.fill("Foundry repo or URI", "foundry://blood_code/docs")
    w.click("Link resource")
    w.sees("Team Docs")
    w.sees("foundry://blood_code/docs")
    w.picture("4_resource")
    w.click("Unlink Team Docs")
    w.gone("foundry://blood_code/docs")


def clean():
    for c in ours("messages", "conversation_inbox"):
        if c["title"] == CLUB: ours("messages", "conversation_erase", conversation_sid=c["sid"])
    for c in ours("contacts", "contact_list_full"):
        if c["router_key"] in KEYS.values(): ours("contacts", "contact_delete", sid=c["sid"])
    for r in router("remote_router_list_full"):
        if r["pubkey"] in KEYS.values(): router("remote_router_delete", sid=r["sid"])


run(steps, clean, [w])
