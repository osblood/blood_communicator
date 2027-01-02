#!/usr/bin/env bash
# Run hostless UI harness & effect tests across ui/link, hmail, hchat, hcal, hcontacts
set -e
cd "$(dirname "$0")/.."
../blood_lib/scripts/hlab.sh window mail_app.main target/hmail
(
    set +e
    cd $([ "$(uname)" = Darwin ] && echo . || echo target/window-$(sed -n 's/.*toolchain: "\([^"]*\)".*/\1/p' workspace.blood)) && BLOOD_CC="${BLOOD_CC:-}" blood test --guard -k "mail_app." -k "link." -k "CommIo" -k "snack stays" -k "times are short" -k "a quote is what" -k "the bar at the bottom"
)
../blood_lib/scripts/hlab.sh window chat_app.main target/hchat
(
    set +e
    cd $([ "$(uname)" = Darwin ] && echo . || echo target/window-$(sed -n 's/.*toolchain: "\([^"]*\)".*/\1/p' workspace.blood)) && BLOOD_CC="${BLOOD_CC:-}" blood test --guard -k "chat_app." -k "CommIo"
)
../blood_lib/scripts/hlab.sh window calendar_app.main target/hcal
(
    set +e
    cd $([ "$(uname)" = Darwin ] && echo . || echo target/window-$(sed -n 's/.*toolchain: "\([^"]*\)".*/\1/p' workspace.blood)) && BLOOD_CC="${BLOOD_CC:-}" blood test --guard -k "calendar_app." -k "CommIo"
)
../blood_lib/scripts/hlab.sh window contacts_app.main target/hcontacts
(
    set +e
    cd $([ "$(uname)" = Darwin ] && echo . || echo target/window-$(sed -n 's/.*toolchain: "\([^"]*\)".*/\1/p' workspace.blood)) && BLOOD_CC="${BLOOD_CC:-}" blood test --guard -k "contacts_app." -k "CommIo"
)
