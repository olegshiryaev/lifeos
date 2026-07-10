---
title: Engineering Principles
status: Accepted
version: 1.0
related_epics:
  - ALL
---

# Инженерные принципы

## 1. Correctness before Cleverness

Понятный и корректный код важнее компактного или «умного».

## 2. Small Complete Increments

Каждый шаг должен быть:

- ограниченным по объёму;
- проверяемым;
- завершённым;
- пригодным для отдельного коммита.

## 3. Tests Protect Behavior

Тесты закрепляют пользовательское и доменное поведение.

Минимальный набор:

- service tests;
- selector tests;
- API tests;
- isolation tests;
- frontend unit tests для критических сценариев.

## 4. Thin Views

Views координируют, но не реализуют бизнес-логику.

## 5. Typed Frontend

TypeScript используется как средство моделирования контракта.

Запрещено скрывать ошибки через необоснованные:

```text
any
as unknown as
non-null assertions
```

## 6. Query Ownership

Каждая TanStack Query mutation должна явно определять:

- какие query инвалидируются;
- нужен ли optimistic update;
- как выполняется rollback;
- какие состояния отображаются пользователю.

## 7. Reuse after Evidence

Общий компонент создаётся, когда повторение уже подтверждено.

Кандидаты на reuse:

- SidePanel;
- ToastProvider;
- EmptyState;
- ErrorState;
- LoadingState;
- ConfirmDelete.

## 8. Explicit Error Handling

Ошибки должны:

- иметь понятный тип;
- быть преобразованы на границе API;
- показываться пользователю ясным сообщением;
- не терять данные формы.

## 9. Documentation Is Part of Delivery

Изменение считается завершённым только после обновления:

- API Contract;
- ADR, если затронута архитектура;
- Release Notes;
- Acceptance Checklist;
- Architecture Review после EPIC.

## 10. Automation over Memory

Повторяющиеся проверки автоматизируются:

- Ruff;
- Pytest;
- ESLint;
- TypeScript;
- Vite build;
- Vitest;
- MkDocs strict build.

## 11. Git History Tells a Story

Коммиты должны быть:

- небольшими;
- тематическими;
- понятными;
- пригодными для revert.

Рекомендуемый формат:

```text
feat(scope): ...
fix(scope): ...
refactor(scope): ...
test(scope): ...
docs(scope): ...
chore(scope): ...
```

## 12. Production Thinking from the Start

Даже локальная разработка учитывает:

- безопасность;
- миграции;
- observability;
- конфигурацию;
- отказоустойчивость;
- стоимость поддержки.
