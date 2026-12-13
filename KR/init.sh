#!/bin/sh
set -eu
cd "$(dirname "$0")"
umask 077
if [ ! -e .env ]; then
  db_password=$(openssl rand -hex 24)
  api_secret=$(openssl rand -hex 32)
  web_secret=$(openssl rand -hex 32)
  service_token=$(openssl rand -hex 32)
  printf 'DB_PASSWORD=%s\nAPI_SECRET=%s\nWEB_SECRET=%s\nSERVICE_TOKEN=%s\n' \
    "$db_password" "$api_secret" "$web_secret" "$service_token" > .env
fi
