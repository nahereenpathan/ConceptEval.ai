#!/bin/sh
# Render start command: migrate, seed demo data, import the problem catalog, then serve.
set -e
cd /workspace
alembic upgrade head
cd /workspace/apps/api
python scripts/seed_data.py
python scripts/import_comprehensive_catalog.py
exec uvicorn app.main:app --host 0.0.0.0 --port "${PORT:-8000}" --proxy-headers --forwarded-allow-ips '*'
