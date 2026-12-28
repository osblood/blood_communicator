#!/usr/bin/env bash
# client/gen from server/gen: the types and the methods of our own contract, for the programs with a window.
# Without what only the server needs: how a row is kept.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p client/gen
for f in server/gen/*_api.blood; do
    sed -e 's/\bcomm\./comm_client./g; s/^namespace comm\b/namespace comm_client/; s/store\.Obin, //' "$f" > target/client.new
    cmp -s target/client.new "client/gen/${f##*/}" || cp target/client.new "client/gen/${f##*/}"
done
rm -f target/client.new
