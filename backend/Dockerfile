# SPDX-License-Identifier: AGPL-3.0-or-later
FROM python:3.13.18-slim-trixie AS packages
RUN pip install --no-cache-dir --root-user-action=ignore uv==0.11.32
WORKDIR /app
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-dev --no-cache --compile-bytecode

FROM python:3.13.18-slim-trixie
# Libraries used by GeoDjango for maps.
RUN apt-get update \
    && apt-get install -y --no-install-recommends libgdal36 libgeos-c1t64 libproj25 \
    && rm -rf /var/lib/apt/lists/*
WORKDIR /app
ENV PATH="/app/.venv/bin:$PATH" PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
COPY --from=packages /app/.venv .venv
COPY . .
# collectstatic needs settings to load, but touches neither the database nor secrets.
RUN DJANGO_SECRET_KEY=build POSTGRES_DB=build POSTGRES_USER=build POSTGRES_PASSWORD=build \
    python manage.py collectstatic --noinput
USER 1000:1000
EXPOSE 8000
CMD ["sh", "-c", "python manage.py migrate --noinput && exec gunicorn champlibre.wsgi --bind 0.0.0.0:8000 --workers 3 --worker-tmp-dir /tmp"]
