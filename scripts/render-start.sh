#!/bin/sh
# Start command for the Render demo: apply migrations, then serve on Render's $PORT.
set -eu
alembic -c migrations/alembic.ini upgrade head
exec uvicorn ai_migration_platform.main:create_app --factory --host 0.0.0.0 --port "${PORT:-8000}"
