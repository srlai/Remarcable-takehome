#!/bin/sh
# Prepares the database, then runs the command it was given.
set -e

python src/manage.py migrate --noinput
python src/manage.py ensure_admin

exec "$@"
