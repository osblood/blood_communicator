"""The service under hero_proc, asked by its owner through hero_router, and by another Hero. See README.md.

The router lets a program of this Hero open a session for a router key (`sessions.session_open_local`). So the calls
come in as those of another Hero, and only the network between two Heroes is left out."""
import json, os, pathlib, re, shutil, socket, struct, subprocess, sys, time

REPO = pathlib.Path(__file__).resolve().parent.parent
VAR = pathlib.Path(os.environ.get("PATH_VAR", pathlib.Path.home() / "hero/var"))
SOCKETS = pathlib.Path(os.environ.get("PATH_SOCKETS", VAR / "sockets"))
NAME = "test_blood_communicator"
DATA = VAR / NAME
SERVER = f"{REPO}/target/hcommunicator --server {NAME} {DATA}/test.sqlite"
ROUTER = SOCKETS / "local/hero_router/rpc_bin.sock"
OURS = SOCKETS / "local" / NAME / "rpc_bin.sock"
OSCHEMA = REPO.parent / "blood_oschema/target/bin/oschema"
ANN, EVE = "a" * 64, "e" * 64
DAY = 86400


def proc(*args, check=True):
    subprocess.run(["hero_proc", "-q", *args], check=check, stdout=subprocess.DEVNULL, stderr=None if check else subprocess.DEVNULL)


def ids(oschemas, service):
    out = subprocess.run([OSCHEMA, "ids", oschemas, service], check=True, capture_output=True, text=True).stdout
    found = {}
    for line in out.splitlines():
        name, one = re.search(r"\S+/\S+/\S+", line), re.search(r"\b[0-9a-f]{16}\b", line)
        if name and one:
            found[name[0].split("/", 1)[1]] = bytes.fromhex(one[0])
    return found


# The form of values on the wire: varints, texts with their length, a byte before what may be missing.
def varint(n):
    out = b""
    while n > 127:
        out, n = out + bytes([n & 127 | 128]), n >> 7
    return out + bytes([n])


def text(s):
    return varint(len(s.encode())) + s.encode()


def when(secs):
    return varint(secs << 1)


def packed(**fields):
    """An object: first a bit for each yes/no and for each that may be missing, then the values, by name.
    True or False is a yes/no, None is missing, a list of one is there."""
    bits, values = [], b""
    for name in sorted(fields):
        x = fields[name]
        if isinstance(x, bool):
            bits.append(x)
        elif x is None or isinstance(x, list):
            bits.append(x is not None)
            values += x[0] if x else b""
        else:
            values += x
    head = bytearray((len(bits) + 7) // 8)
    for i, on in enumerate(bits):
        head[i // 8] |= on << (i % 8)
    return bytes(head) + values


def call(path, session, method, params=b""):
    """The status and the bytes of one answer."""
    body = bytes([0x22]) + session + method + varint(1) + params
    with socket.socket(socket.AF_UNIX) as s:
        s.settimeout(10)
        s.connect(str(path))
        s.sendall(struct.pack("<I", len(body)) + body)
        f = s.makefile("rb")
        got = f.read(struct.unpack("<I", f.read(4))[0])
    return got[1], got[2:]


def session_of(router_key):
    ask = packed(service=text(NAME), hero=None, clients=varint(0), flow=text(""), vid=varint(0), lang=None, user_key=None, router_key=[text(router_key)], anonymous=False)
    status, got = call(ROUTER, bytes(16), ROUTER_IDS["sessions/session_open_local"], ask)
    must(status == 0, f"the router opens no session: {got!r}")
    # rpc_session comes after the router key, with its length before it.
    at = got.index(router_key.encode()) + 64
    must(got[at] == 16, f"another form of session: {got!r}")
    return got[at + 1:at + 17]


def own(method, service=NAME, **params):
    """As the owner: JSON through hero_router."""
    domain, name = method.split("/")
    with socket.socket(socket.AF_UNIX) as s:
        s.settimeout(20)
        s.connect(str(SOCKETS / "local/hero_router/rpc.sock"))
        body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": name, "params": params}).encode()
        s.sendall(f"POST /local/{service}/api/{domain}/rpc HTTP/1.1\r\nHost: x\r\nConnection: close\r\nContent-Type: application/json\r\nContent-Length: {len(body)}\r\n\r\n".encode() + body)
        head, _, rest = s.makefile("rb").read().partition(b"\r\n\r\n")
    if b"chunked" in head.lower():
        out = b""
        while rest:
            size, _, rest = rest.partition(b"\r\n")
            n = int(size, 16)
            if n == 0:
                break
            out, rest = out + rest[:n], rest[n + 2:]
        rest = out
    got = json.loads(rest)
    if "error" in got:
        raise RuntimeError(f"{method}: {got['error']['message']}")
    return got["result"]


def must(true, why):
    if not true:
        raise RuntimeError(why)


def router(method, **params):
    return own("remoting/" + method, service="hero_router", **params)


def grant_of(key):
    """What the router lets this key call at the service of this test."""
    return [f"{r['service']}/{r['domain']}/{r['method']}" for g in router("access_grant_list_full") if g["subject"] == key for r in g["access"]]


def forget_at_router():
    """The Heroes of this test are nobody's: a row and a grant of theirs can only come from here."""
    for g in router("access_grant_list_full"):
        if g["subject"] in (ANN, EVE):
            router("access_grant_delete", sid=g["sid"])
    for r in router("remote_router_list_full"):
        if r["pubkey"] in (ANN, EVE):
            router("remote_router_delete", sid=r["sid"])


def answers():
    for _ in range(200):
        try:
            if OURS.exists() and own("contacts/request_box") == []:
                return
        except (OSError, ValueError, RuntimeError):
            pass
        time.sleep(0.05)
    raise RuntimeError(f"the server does not answer: hero_proc service logs {NAME}")


def refused(method, **params):
    try:
        own(method, **params)
    except RuntimeError:
        return True
    return False


def steps():
    print("1. hero_proc starts the server")
    proc("service", "add", NAME, "--description", "test of blood_communicator, taken out after it")
    proc("service", "add-job", NAME, "server", "--exec", f"exec {SERVER}", "--restart", "on-failure", "--restart-delay", "100")
    proc("service", "start", NAME)
    answers()

    print("2. another Hero gets to the domain guest, and to nothing else")
    ann, eve = session_of(ANN), session_of(EVE)
    guest = lambda who, method, params=b"": call(OURS, who, IDS["guest/" + method], params)
    status, me = guest(ann, "visitor_whoami")
    must(status == 0 and ANN.encode() in me, f"who am I: {status} {me!r}")
    others = [m for m in IDS if not m.startswith("guest/")]
    for m in others:
        must(call(OURS, ann, IDS[m])[0] == 4, f"another Hero got into {m}")
    print(f"   {len(others)} methods refused")

    print("3. it asks to be let in, and writes")
    message = lambda sid, words: packed(message_sid=text(sid), group_key=text(""), text=text(words), sent_at=when(int(time.time())), edited_at=None, deleted=False, reply_to_sid=None, reply_mine=False)
    status, why = guest(ann, "message_put", message("0001", "hello"))
    must(status == 1 and b"contact_ask" in why, f"a stranger may write: {status} {why!r}")
    must(guest(ann, "contact_ask", packed(name=text("Ann"), note=text("it is me")))[0] == 0, "it may not ask")
    box = own("contacts/request_box")
    must([(r["router_key"], r["name"]) for r in box] == [(ANN, "Ann")], f"request box: {box}")
    contact = own("contacts/request_accept", request_sid=box[0]["sid"])
    status, got = guest(ann, "message_put", message("0001", "hello"))
    must(status == 0, f"a contact may not write: {got!r}")
    guest(ann, "message_put", message("0001", "hello"))
    inbox = own("messages/conversation_inbox")
    must(len(inbox) == 1 and inbox[0]["unread"] == 1 and inbox[0]["last_preview"] == "hello", f"inbox: {inbox}")

    print("4. it sees when we are busy, once it has the right")
    noon = (int(time.time()) // DAY + 2) * DAY + DAY // 2
    event = own("calendar/event_save", event={"title": "test_ lunch", "description": "", "place": "", "start_time": noon, "end_time": noon + 3600, "is_all_day": False, "status": "published", "calendar_sid": "", "private": False, "show_free": False, "repeat": "", "tags": [], "attendees": []})
    day = packed(start_time=when(noon - DAY // 2), end_time=when(noon + DAY // 2))
    must(guest(ann, "busy_list", day)[0] == 1, "busy times without a right")
    grant = own("access/grant_set", data={"subject_kind": "contact", "subject_sid": contact["sid"], "right": "calendar_busy", "item_sid": event["calendar_sid"]})
    status, got = guest(ann, "busy_list", day)
    must(status == 0 and got[0] == 1, f"busy times with a right: {status} {got!r}")
    status, got = guest(ann, "event_list", day)
    must(status == 1 and b"lunch" not in got, "it reads what the event is")
    must(guest(eve, "busy_list", day)[0] == 1, "a stranger sees busy times")
    own("access/grant_delete", sid=grant)
    must(guest(ann, "busy_list", day)[0] == 1, "the right was taken back, and still holds")

    print("5. nobody writes past the methods, and a message for a Hero that is not there waits")
    must(refused("calendar/event_delete", sid=event["sid"]), "event_delete is open")
    own("messages/message_send", req={"contact_sid": contact["sid"], "conversation_sid": "", "text": "hello Ann"})
    for _ in range(300):
        waiting = own("outbox/sending_open")
        if waiting and waiting[0]["attempts"] > 0:
            break
        time.sleep(0.05)
    must(len(waiting) == 1 and waiting[0]["attempts"] > 0 and waiting[0]["state"] == "waiting", f"outbox: {waiting}")
    print(f"   after {waiting[0]['attempts']} try: {waiting[0]['last_error']}")

    print("6. a group: who is in it gets all of it, and nobody else does")
    group = own("messages/group_new", req={"title": "test_ club", "contact_sids": [contact["sid"]]})
    said = own("messages/message_send", req={"contact_sid": "", "conversation_sid": group["sid"], "text": "hello club"})
    must(said["state"] == "waiting", f"nobody has it yet: {said}")
    none = varint(0)
    has = packed(member=text(ANN), version=varint(1), heads=none, read_at=when(0), signature=text(""))
    sync = lambda who: guest(who, "group_sync", packed(group_key=text(group["group_key"]), sign_key=text("ab" * 32), mine=has, has=none, entries=none, proof=none))
    status, got = sync(ann)
    must(status == 0 and b"hello club" in got and b"group.made" in got, f"a member does not get it: {status} {got[:300]!r}")
    must(sync(eve)[0] == 1, "a stranger gets the group")
    states = own("groups/member_states", conversation_sid=group["sid"])
    must([(m["admin"], m["heard"]) for m in states] == [(True, True), (False, False)], f"members: {states}")
    must(refused("groups/stored_entry_set", data={}), "stored_entry_set is open")
    must(refused("groups/door_set", data={}), "door_set is open")
    must(any(s["kind"] == "group_hello" for s in own("outbox/sending_open")), "no hello waits for the new member")

    print("7. the router knows the member now, and lets it in to guest, and to nothing else")
    for _ in range(200):
        if grant_of(ANN):
            break
        time.sleep(0.05)
    must(grant_of(ANN) == [f"{NAME}/guest/*"], f"grant of the member: {grant_of(ANN)}")
    must([r["name"] for r in router("remote_router_list_full") if r["pubkey"] == ANN] == ["ann-aaaaaaaaaaaa"], "the router does not know the member")
    must(grant_of(EVE) == [], "a stranger was let in")
    may = lambda domain, method: router("access_check", req={"pubkey": ANN, "service": NAME, "domain": domain, "method": method})["allowed"]
    must(may("guest", "group_sync") and not may("messages", "conversation_inbox"), "the router lets the member in to the wrong things")

    print("8. it stops by itself, and its rows are there after it")
    proc("service", "stop", NAME)
    for _ in range(300):
        if not OURS.exists():
            break
        time.sleep(0.05)
    must(not OURS.exists(), "the server did not stop by itself: its socket is still there")
    proc("service", "start", NAME)
    for _ in range(200):
        try:
            if len(own("messages/conversation_inbox")) == 2 and own("messages/message_search", text="hello club")[0]["entry"].endswith("/3"):
                break
        except (OSError, ValueError, RuntimeError):
            pass
        time.sleep(0.05)
    else:
        raise RuntimeError("the conversation is gone after a restart")


def clean():
    forget_at_router()
    proc("service", "stop", NAME, check=False)
    proc("service", "remove", NAME, check=False)
    shutil.rmtree(DATA, ignore_errors=True)
    shutil.rmtree(OURS.parent, ignore_errors=True)


ROUTER_IDS = ids(REPO.parent / "hero_router/services/hero_router/oschemas", "hero_router")
IDS = ids(REPO / "services/blood_communicator/oschemas", NAME)
clean()
DATA.mkdir(parents=True)
try:
    steps()
    print("all good")
except Exception as e:
    print(f"WRONG: {e}")
    sys.exit(1)
finally:
    clean()
