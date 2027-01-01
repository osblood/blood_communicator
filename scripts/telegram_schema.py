#!/usr/bin/env python3
"""Writes lib/telegram/schema.blood: of the schema that Telegram publishes, only what our calls and their answers need.
  telegram_schema.py API.tl MTPROTO.tl
Both files are at https://core.telegram.org/schema and in the repo of grammers. The first has `// LAYER n` in it."""
import collections, re, sys
from pathlib import Path

CALLS = """auth.sendCode auth.signIn auth.checkPassword auth.logOut account.getPassword users.getUsers messages.getDialogs messages.getHistory
messages.sendMessage messages.readHistory channels.readHistory invokeWithLayer initConnection""".split()
KEY = """resPQ p_q_inner_data p_q_inner_data_dc server_DH_params_fail server_DH_params_ok server_DH_inner_data client_DH_inner_data dh_gen_ok dh_gen_retry
dh_gen_fail req_pq_multi req_DH_params set_client_DH_params msgs_ack bad_msg_notification bad_server_salt rpc_error new_session_created""".split()


def main():
    if len(sys.argv) != 3: sys.exit(__doc__)
    api = Path(sys.argv[1]).read_text()
    types, calls, in_calls = collections.defaultdict(list), {}, False
    for line in map(str.strip, api.splitlines()):
        if line.startswith("---"): in_calls = line == "---functions---"; continue
        if not line or line.startswith("//") or "#" not in line.split(" ")[0]: continue
        made = line.rsplit("=", 1)[1].strip(" ;")
        if in_calls: calls[line.split("#")[0]] = line
        else: types[made].append(line)

    def used(line):
        for field in line.rsplit("=", 1)[0].split()[1:]:
            if ":" in field: yield from re.findall(r"[A-Za-z_.0-9]+", field.split(":", 1)[1].split("?")[-1])

    lines = [calls[c] for c in CALLS]
    seen, todo = set(), [w for l in lines for w in [*used(l), *re.findall(r"[A-Za-z_.0-9]+", l.rsplit("=", 1)[1])]]
    while todo:
        t = todo.pop()
        if t in seen or t not in types: continue
        seen.add(t)
        for l in types[t]: lines.append(l); todo += used(l)
    key = {l.split("#")[0]: l for l in Path(sys.argv[2]).read_text().splitlines() if "#" in l.split(" ")[0]}
    lines += [key[k] for k in KEY]
    layer = re.search(r"LAYER (\d+)", api)[1]
    text = "\\n".join(re.sub(r"\{X:Type\} ", "", l.rsplit("=", 1)[0].strip()) for l in lines)
    assert "$" not in text and '"' not in text and "{" not in text
    out = Path(__file__).resolve().parent.parent / "lib/telegram/schema.blood"
    out.write_text(f"/// The part of Telegram's own schema that we use. Written by `scripts/telegram_schema.py`. Do not edit: it is written again.\n"
                   f"namespace telegram\n\npub const LAYER: i64 = {layer}\npriv const SCHEMA: str = \"{text}\"\n")
    print(f"{out}: {len(lines)} forms, layer {layer}")


main()
