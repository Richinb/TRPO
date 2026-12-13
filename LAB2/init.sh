#!/bin/sh
set -eu
umask 077
if [ ! -e .env ]; then
  printf 'DB_PASSWORD=%s\nSECRET_KEY=%s\n' "$(openssl rand -hex 20)" "$(openssl rand -hex 40)" > .env
fi
