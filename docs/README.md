# LifeOS Documentation

Документация собирается с помощью MkDocs Material.

## Запуск

Из корня репозитория:

```powershell
docker compose -f compose.docs.yaml up
```

Открыть:

```text
http://localhost:8001
```

## Проверка production-сборки

```powershell
docker compose -f compose.docs.yaml run --rm docs build --strict
```

## Остановка

```powershell
docker compose -f compose.docs.yaml down
```

## Добавление страницы

1. Создать Markdown-файл в `docs/`.
2. Добавить страницу в `nav` файла `mkdocs.yml`.
3. Проверить локальную сборку.
4. Обновить связанные ссылки.
