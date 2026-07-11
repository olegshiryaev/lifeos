# LifeOS CLI

## Команды

```bash
python -m tools.lifeos.main doctor
python -m tools.lifeos.main status
python -m tools.lifeos.main version
```

`doctor` проверяет Python, Git, Docker, Docker Compose, контейнеры и API.

## Переменные окружения

```text
LIFEOS_HEALTH_URL
APP_ENVIRONMENT
```

По умолчанию health endpoint:

```text
http://localhost:8000/api/health/
```

## Exit codes

- `0` — критических ошибок нет;
- `1` — хотя бы одна обязательная проверка завершилась ошибкой.
