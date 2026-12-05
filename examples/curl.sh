#!/usr/bin/env bash
# Craigslist API 的 curl 示例：所有能力都发到同一个地址，只换 action 和 params。
# curl examples for the Craigslist API: every capability uses the same URL; only action and params change.
#
#   export EVERYINFRA_API_KEY=<your API key>
#   bash examples/curl.sh search "standing desk"
#   bash examples/curl.sh posting_detail "<listing url>" # search 结果里的 url / the url from a search row
#   bash examples/curl.sh search_suggest bik
#   bash examples/curl.sh areas
set -euo pipefail
: "${EVERYINFRA_API_KEY:?Set EVERYINFRA_API_KEY first: https://everyinfra.com/docs#quickstart}"
action=${1:?"usage: bash examples/curl.sh <search|posting_detail|search_suggest|areas> <value>"}
value=${2:-}
need() { [ -n "$value" ] || { echo "value: a keyword or a listing url" >&2; exit 2; }; }

case "$action" in
  search | search_suggest) need; params="{\"keyword\":\"$value\"}" ;;
  posting_detail)          need; params="{\"url\":\"$value\"}" ;;
  areas)                   params="{}" ;;
  *) echo "unknown action: $action (use search, posting_detail, search_suggest or areas)" >&2; exit 2 ;;
esac

curl -sS -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d "{\"platform\":\"craigslist\",\"action\":\"$action\",\"params\":$params}"
echo
