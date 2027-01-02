#!/usr/bin/env bash
# Two people on two Heroes use hmail and hchat: this account, and root of this machine
set -e
cd "$(dirname "$0")/.."
ui_test/two_heroes.py ${PICTURES:-}
