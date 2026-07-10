# Django Production Settings

## Settings module

Production-like environments use:

```text
config.settings.production
```

The module imports shared settings from `base.py` and overrides only
environment-specific behavior.

## Required variables

```text
DJANGO_SECRET_KEY
DJANGO_ALLOWED_HOSTS
DATABASE_PASSWORD
```

A missing secret key or database password stops the application immediately.

## HTTP-only staging check

Before HTTPS is configured:

```env
DJANGO_SECURE_SSL_REDIRECT=False
DJANGO_SECURE_COOKIES=False
DJANGO_SECURE_HSTS_SECONDS=0
```

## HTTPS staging

After Nginx and TLS are working:

```env
DJANGO_SECURE_SSL_REDIRECT=True
DJANGO_SECURE_COOKIES=True
DJANGO_SECURE_HSTS_SECONDS=3600
DJANGO_SECURE_HSTS_INCLUDE_SUBDOMAINS=False
DJANGO_SECURE_HSTS_PRELOAD=False
```

Do not enable preload during early staging.

## Logging

Django and Gunicorn log to stdout/stderr. Docker collects these streams:

```bash
docker compose \
  --env-file .env.production \
  -f compose.production.yaml \
  logs -f backend
```

This is preferable to writing log files inside an ephemeral container.

## WhiteNoise

WhiteNoise is configured as a fallback for collected Django static files.
The frontend Nginx container also mounts the shared static volume and serves
`/static/` directly.
