# EPIC-002 — Tasks Architecture Review

## Статус

Tasks v0.1 завершён и прошёл функциональную приёмку.

## Что получилось хорошо

- модульный монолит;
- Service Layer;
- Selectors;
- Domain Events;
- отдельные action-endpoint’ы;
- изоляция пользователей;
- TanStack Query и единая invalidation;
- законченные сценарии Inbox, Today, Upcoming и Completed.

## Что стоит улучшить

### Domain Exceptions

Вместо `ValueError` позже стоит ввести доменные исключения.

### Status и due_date

До Calendar нужно окончательно решить:
- `status` описывает жизненный цикл;
- `due_date` описывает плановую дату;
- Today лучше рассматривать как представление по дате.

### Повторяющиеся панели

Нужно выделить reusable-компонент:

```text
components/overlays/SidePanel.tsx
```

### Toast

Локальный state стоит заменить на:

```text
ToastProvider
useToast()
```

### Формы

CreateTaskForm и TaskDetailsPanel частично дублируют поля. Нужен общий `TaskFormFields` или `useTaskForm`.

## Reusable foundations

### Backend

```text
api/
models.py
services.py
selectors.py
tests/
admin.py
```

### Frontend

```text
api.ts
hooks.ts
mutations.ts
types.ts
components/
pages/
```

## Архитектурные решения

1. CRUD-сущности используют `ModelViewSet + DefaultRouter`.
2. Доменные переходы выполняются через отдельные actions.
3. Все бизнес-изменения проходят через Service Layer.
4. Повторяющиеся запросы живут в selectors.
5. Значимые действия создают Timeline event.
6. Каждая frontend mutation явно инвалидирует связанные query.

## Технический долг

### P1 — до Calendar

- уточнить роль `today` в Task.Status;
- согласовать `status` и `due_date`.

### P2 — до третьего большого frontend-модуля

- выделить `SidePanel`;
- внедрить `ToastProvider`;
- выделить общие loading/error/empty states.

### P3 — до публичного релиза

- расширить frontend-тесты;
- добавить Error Boundary;
- добавить CI;
- добавить observability.

## Итог

```text
EPIC-002 Tasks — Architecture Review Approved
```

Следующий шаг:

```text
EPIC-003 — Habits Product Discovery
```
