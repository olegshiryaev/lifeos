# Tasks v0.1

## Статус

Release Candidate

## Что умеет пользователь

- создать задачу из Home;
- создать задачу из Inbox и Today;
- увидеть Inbox;
- увидеть задачи на сегодня;
- увидеть будущие задачи;
- завершить задачу одним кликом;
- перенести задачу на сегодня;
- перенести задачу на завтра;
- открыть детали;
- изменить название, описание, приоритет и дату;
- связать задачу с целью;
- отменить задачу;
- удалить задачу;
- переоткрыть завершённую задачу;
- увидеть события Tasks в Timeline;
- увидеть счётчик задач на Home.

## Доменные гарантии

- завершение выполняется только через `complete`;
- отмена выполняется только через `cancel`;
- переоткрытие выполняется только через `reopen`;
- `completed_at` управляется backend;
- пользователь видит только свои задачи;
- задача может быть связана только с собственной целью.

## API

```text
GET    /api/tasks/
POST   /api/tasks/
GET    /api/tasks/{uuid}/
PATCH  /api/tasks/{uuid}/
DELETE /api/tasks/{uuid}/

POST   /api/tasks/{uuid}/complete/
POST   /api/tasks/{uuid}/reopen/
POST   /api/tasks/{uuid}/move-to-today/
POST   /api/tasks/{uuid}/move-to-tomorrow/
POST   /api/tasks/{uuid}/cancel/

GET    /api/tasks/summary/
GET    /api/tasks/today/
GET    /api/tasks/upcoming/
```

## Quality Gate

- Ruff;
- Pytest;
- ESLint;
- TypeScript;
- Vite build;
- frontend unit tests.

## Следующая версия

Tasks v0.2:

- подзадачи;
- повторения;
- напоминания;
- главный фокус;
- drag and drop;
- batch actions.
