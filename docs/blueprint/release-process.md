---
title: Release Process
status: Accepted
version: 1.0
---

# Процесс выпуска

## Жизненный цикл EPIC

```mermaid
flowchart TD
    Idea --> Discovery
    Discovery --> Domain
    Domain --> Contract[API Contract]
    Contract --> Architecture
    Architecture --> Implementation
    Implementation --> Testing
    Testing --> Documentation
    Documentation --> RC[Release Candidate]
    RC --> Acceptance
    Acceptance --> Release
    Release --> Review[Architecture Review]
    Review --> Retrospective
```

## 1. Discovery

Фиксируются:

- проблема пользователя;
- пользовательские сценарии;
- границы EPIC;
- критерии успеха;
- интеграции с существующими модулями.

## 2. Domain Design

Определяются:

- сущности;
- состояния;
- инварианты;
- доменные действия;
- события.

## 3. API Contract

До реализации frontend фиксируются:

- endpoint;
- request;
- response;
- errors;
- pagination;
- permissions.

## 4. Architecture

Создаётся ADR, если решение:

- влияет на несколько модулей;
- меняет фундаментальный паттерн;
- трудно обратимо;
- создаёт долгосрочные последствия.

## 5. Implementation

Код выпускается небольшими вертикальными инкрементами.

## 6. Testing

Обязательны применимые проверки:

```text
ruff check
ruff format
pytest
eslint
tsc
vite build
vitest
mkdocs build --strict
```

## 7. Documentation

Обновляются:

- EPIC;
- API Contract;
- ADR;
- Release Notes;
- Acceptance Checklist.

## 8. Release Candidate

Функциональность реализована и готова к ручной приёмке.

## 9. Acceptance

Проверяются реальные пользовательские сценарии.

## 10. Release

Фиксируются:

- версия;
- release notes;
- migration notes;
- известные ограничения.

## 11. Architecture Review

После EPIC анализируются:

- удачные решения;
- технический долг;
- кандидаты на reuse;
- изменения Blueprint.

## 12. Retrospective

Команда отвечает:

1. Что получил пользователь?
2. Что стало лучше в архитектуре?
3. Что можно сделать проще в следующий раз?

## Версионирование

Используется семантическая модель:

```text
MAJOR.MINOR.PATCH
```

Для внутренних модулей допустимы версии:

```text
Tasks v0.1
Habits v0.1
Blueprint v1.0
```
