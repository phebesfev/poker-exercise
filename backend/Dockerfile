FROM python:3.12-slim

WORKDIR /app

# Install Poetry & deps
COPY pyproject.toml poetry.lock* README.md /app/
RUN pip install --no-cache-dir --break-system-packages poetry \
    && poetry config virtualenvs.create false \
    && poetry install --without dev --no-interaction --no-ansi

# Copy source
COPY src /app/src
COPY wait-for-postgres.sh /app/
RUN chmod +x /app/wait-for-postgres.sh

# Env vars
ENV PYTHONPATH=/app

# Entrypoint is handled in docker-compose (wait-for-postgres.sh)

RUN apt-get update && apt-get install -y postgresql-client && rm -rf /var/lib/apt/lists/*

