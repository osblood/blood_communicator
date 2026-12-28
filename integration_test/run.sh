#!/usr/bin/env bash
# target/blood_communicator as a real service, with calls as another Hero. About 5 seconds.
set -euo pipefail
cd "$(dirname "$0")/.."
[ -x target/blood_communicator ] || { echo "first: make build"; exit 1; }
exec python3 integration_test/run.py
