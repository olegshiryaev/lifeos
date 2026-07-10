---
title: LifeOS Documentation
status: Accepted
version: 1.0
---

# LifeOS Documentation

**LifeOS** — персональная операционная система, которая помогает человеку понимать своё настоящее, двигаться к целям и принимать более осознанные решения каждый день.

## С чего начать

<div class="grid cards" markdown>

-   :material-compass-outline:{ .lg .middle } **Blueprint**

    ---

    Философия, продуктовые принципы и правила принятия решений.

    [:octicons-arrow-right-24: Открыть Blueprint](blueprint/index.md)

-   :material-sitemap-outline:{ .lg .middle } **Архитектура**

    ---

    Устройство backend, frontend, событийной модели и интеграций.

    [:octicons-arrow-right-24: Открыть архитектуру](architecture/index.md)

-   :material-file-document-edit-outline:{ .lg .middle } **ADR**

    ---

    История значимых архитектурных решений и их обоснований.

    [:octicons-arrow-right-24: Открыть ADR](adr/index.md)

-   :material-rocket-launch-outline:{ .lg .middle } **EPIC и релизы**

    ---

    Продуктовые исследования, планы реализации и результаты выпусков.

    [:octicons-arrow-right-24: Открыть EPIC](epics/index.md)

</div>

## Главная идея

> LifeOS существует не для того, чтобы сделать человека более занятым.  
> Он помогает направлять внимание на действительно важные вещи.

## Модель продукта

```mermaid
flowchart TD
    Home[Daily Workspace] --> Tasks
    Home --> Goals
    Home --> Habits
    Tasks --> Timeline
    Goals --> Timeline
    Habits --> Timeline
    Timeline --> Analytics
    Analytics --> AI[AI Assistant]
```

## Локальный запуск документации

```powershell
docker compose -f compose.docs.yaml up
```

После запуска документация доступна по адресу:

```text
http://localhost:8001
```
