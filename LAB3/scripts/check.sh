#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
port=${APP_PORT:-8008}
expected_status=${EXPECTED_STATUS:-200}
response=$(mktemp)
trap 'rm -f "$response"' EXIT
attempt=0
while :; do
  status=$(curl --silent --max-time 3 --output "$response" --write-out '%{http_code}' "http://127.0.0.1:$port/" || true)
  if [ "$status" != "000" ] && [ -n "$status" ]; then
    break
  fi
  attempt=$((attempt + 1))
  if [ "$attempt" -ge 30 ]; then
    echo "The HTTP service did not start" >&2
    exit 1
  fi
  sleep 1
done
printf 'HTTP status %s (expected %s)\n' "$status" "$expected_status"
test "$status" = "$expected_status"
grep -q 'Лабораторная работа № 3' "$response"
printf 'Mounted template rendered\n'
grep -Eq '^[0-9T:.+-]+ ([0-9]+\.){3}[0-9]+ GET .* 200$' logs/access.log
printf 'Access log contains a timestamp, IP address and status\n'
subnet=$(docker network inspect Kolesnikov --format '{{(index .IPAM.Config 0).Subnet}}')
test "$subnet" = '10.20.2.0/24'
docker compose exec -T web python manage.py test
