#!/bin/sh
set -eu
cd "$(dirname "$0")"
umask 077
mkdir -p logs
if [ ! -e .env ]; then
  printf 'DB_PASSWORD=%s\nSECRET_KEY=%s\n' "$(openssl rand -hex 20)" "$(openssl rand -hex 40)" > .env
fi
if ! grep -q '^TEMPLATE_SOURCE=' .env; then
  printf 'TEMPLATE_SOURCE="%s/templates"\n' "$(pwd)" >> .env
fi
