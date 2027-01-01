"""The service of this Hero, asked as the owner: JSON through hero_router."""
import json, os, socket
from pathlib import Path

ROUTER = Path(os.environ.get("PATH_SOCKETS", Path.home() / "hero/var/sockets")) / "local/hero_router/rpc.sock"


def ask(path, method, **params):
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
