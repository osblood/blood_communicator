#!/usr/bin/env bash
# target/hcommunicator as a real service, with calls as another Hero. About 5 seconds.
set -euo pipefail
cd "$(dirname "$0")/.."
[ -x target/hcommunicator ] || { echo "first: make build"; exit 1; }
exec python3 integration_test/run.py
