# Архитектура

## Основные принципы

Архитектура LifeOS опирается на:

- modular monolith;
- domain first;
- service layer;
- selectors;
- domain events;
- stable API contracts;
- feature-based frontend;
- evolutionary architecture.

Подробности:

- [Архитектурные принципы](../blueprint/architecture-principles.md)
- [Инженерные принципы](../blueprint/engineering-principles.md)
- [Глоссарий](../blueprint/glossary.md)

## Базовый поток

```mermaid
flowchart LR
    UI --> API
    API --> Service
    Service --> Model
    Service --> Event
    Event --> Timeline
    Timeline --> Analytics
    Analytics --> AI
```
