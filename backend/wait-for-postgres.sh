#!/bin/sh
set -e

until pg_isready -h db -p 5432 -U postgres; do
  echo "⏳ Waiting for Postgres..."
  sleep 1
done

echo "✅ Postgres is ready - starting API"
exec uvicorn src.app.main:app --host 0.0.0.0 --port 8000
