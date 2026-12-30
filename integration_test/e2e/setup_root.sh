#!/usr/bin/env bash
# Once on a machine: our router knows the Hero of root as `root`, and may do everything there. Needs sudo. It can be run
# again: what is right stays as it is.
set -euo pipefail
rpc() { # rpc WHO METHOD PARAMS: a method of remoting at our router, or at that of root
  local to=("$HOME"); [ "$1" = root ] && to=(/root)
  local as=(); [ "$1" = root ] && as=(sudo -n)
  "${as[@]}" curl -sS -m 60 --unix-socket "${to[0]}/hero/var/sockets/local/hero_router/rpc.sock" -H 'Content-Type: application/json' \
    http://x/local/hero_router/api/remoting/rpc -d "$(jq -nc --arg m "$2" --argjson p "$3" '{jsonrpc:"2.0",id:1,method:$m,params:$p}')" |
    jq -ce 'if .error then error(.error.message // (.error|tostring)) else .result end'
}
me=$(rpc me info_get '{}' | jq -r .pubkey)
root=$(rpc root info_get '{}' | jq -r .pubkey)

name=$(rpc me remote_router_list_full '{}' | jq -r --arg k "$root" '.[] | select(.pubkey == $k).name')
case "$name" in
  root) echo "our router knows root" ;;
  "") rpc me remote_router_set "$(jq -nc --arg k "$root" '{data:{pubkey:$k,name:"root",description:"root on this machine",ui_source_local:true}}')" >/dev/null; echo "our router now knows root" ;;
  *) echo "our router knows root as \"$name\", and a router has one name. Delete that row (this also takes away what root may do here), and run this again."; exit 1 ;;
esac

mine=$(rpc root access_grant_list_full '{}' | jq -c --arg k "$me" '[.[] | select(.subject == $k)][0] // {subject: $k, access: [], note: "the Hero of the user who tests here"}')
if [ "$(jq -r '.admin // false' <<<"$mine")" = true ]; then echo "we are an administrator there"
else rpc root access_grant_set "$(jq -c '{data: (. + {admin: true})}' <<<"$mine")" >/dev/null; echo "we are now an administrator there"; fi
