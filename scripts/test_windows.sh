#!/usr/bin/env bash
# hcal, hcontacts and hchat are used, against the service that runs here (PICTURES=folder)
set -e
cd "$(dirname "$0")/.."
(
    set +e
    ui_test/test_hcal.py ${PICTURES:-} & a=$!
    ui_test/test_hchat.py ${PICTURES:-} & c=$!
    ui_test/test_hcontacts.py ${PICTURES:-}
    b=$?
    wait $a && wait $c && exit $b
)
ui_test/test_links.py ${PICTURES:-}
ui_test/test_others.py ${PICTURES:-}
ui_test/test_happ.py ${PICTURES:-}
