# Tasks API Contract

# EPIC-002 --- Sprint 0

## Назначение

Этот документ фиксирует внешний API-контракт модуля Tasks до начала
реализации backend и frontend.

Frontend не должен зависеть от внутренних Django-моделей.

------------------------------------------------------------------------

# Base URL

``` text
/api/tasks/
```

Все endpoint'ы требуют авторизации.

------------------------------------------------------------------------

# Task Object

``` json
{
  "uuid": "2d6bd135-2bb1-493a-bae9-e4fd31f09a4c",
  "title": "Подготовить Tasks API Contract",
  "description": "Зафиксировать endpoint’ы и JSON-схемы",
  "status": "today",
  "priority": "high",
  "due_date": "2026-07-11",
  "goal": {
    "uuid": "76e5c770-10e1-4cb4-a220-5d186669fb8d",
    "title": "Разработать LifeOS v0.1"
  },
  "completed_at": null,
  "created_at": "2026-07-10T10:15:00+03:00",
  "updated_at": "2026-07-10T10:15:00+03:00"
}
```

------------------------------------------------------------------------

# Status Values

``` text
inbox
planned
today
in_progress
completed
cancelled
archived
```

------------------------------------------------------------------------

# Priority Values

``` text
low
medium
high
```

------------------------------------------------------------------------

# 1. List Tasks

## Request

``` http
GET /api/tasks/
```

## Optional Query Parameters

``` text
status
priority
due_date
goal
search
ordering
page
```

## Examples

``` http
GET /api/tasks/?status=today
```

``` http
GET /api/tasks/?status=inbox&priority=high
```

``` http
GET /api/tasks/?search=LifeOS
```

``` http
GET /api/tasks/?ordering=due_date
```

## Response

``` json
{
  "count": 2,
  "next": null,
  "previous": null,
  "results": [
    {
      "uuid": "2d6bd135-2bb1-493a-bae9-e4fd31f09a4c",
      "title": "Подготовить Tasks API Contract",
      "description": "",
      "status": "today",
      "priority": "high",
      "due_date": "2026-07-11",
      "goal": null,
      "completed_at": null,
      "created_at": "2026-07-10T10:15:00+03:00",
      "updated_at": "2026-07-10T10:15:00+03:00"
    }
  ]
}
```

------------------------------------------------------------------------

# 2. Create Task

## Request

``` http
POST /api/tasks/
```

## Minimal Payload

``` json
{
  "title": "Позвонить маме"
}
```

## Full Payload

``` json
{
  "title": "Подготовить Tasks API Contract",
  "description": "Зафиксировать endpoint’ы и JSON-схемы",
  "status": "today",
  "priority": "high",
  "due_date": "2026-07-11",
  "goal_uuid": "76e5c770-10e1-4cb4-a220-5d186669fb8d"
}
```

## Rules

-   `title` обязателен;
-   если `status` не передан, используется `inbox`;
-   если `priority` не передан, используется `medium`;
-   `due_date` может быть `null`;
-   `goal_uuid` может быть `null`;
-   пользователь может привязать задачу только к собственной цели.

## Response

``` http
201 Created
```

``` json
{
  "uuid": "2d6bd135-2bb1-493a-bae9-e4fd31f09a4c",
  "title": "Подготовить Tasks API Contract",
  "description": "Зафиксировать endpoint’ы и JSON-схемы",
  "status": "today",
  "priority": "high",
  "due_date": "2026-07-11",
  "goal": {
    "uuid": "76e5c770-10e1-4cb4-a220-5d186669fb8d",
    "title": "Разработать LifeOS v0.1"
  },
  "completed_at": null,
  "created_at": "2026-07-10T10:15:00+03:00",
  "updated_at": "2026-07-10T10:15:00+03:00"
}
```

## Side Effects

-   создаётся Timeline event `task.created`;
-   Home Dashboard должен обновить счётчики;
-   задача без даты попадает в Inbox.

------------------------------------------------------------------------

# 3. Retrieve Task

## Request

``` http
GET /api/tasks/{uuid}/
```

## Response

``` http
200 OK
```

Возвращается полный Task Object.

## Not Found

``` http
404 Not Found
```

Пользователь не должен видеть существование чужих задач.

------------------------------------------------------------------------

# 4. Update Task

## Request

``` http
PATCH /api/tasks/{uuid}/
```

## Example Payload

``` json
{
  "title": "Подготовить финальный Tasks API Contract",
  "priority": "medium",
  "due_date": "2026-07-12"
}
```

## Rules

-   передаются только изменяемые поля;
-   `completed_at` нельзя изменять напрямую;
-   завершение выполняется отдельным action endpoint;
-   чужую цель назначить нельзя.

## Response

``` http
200 OK
```

Возвращается обновлённый Task Object.

## Side Effects

-   создаётся Timeline event `task.updated`, если изменились значимые
    поля.

------------------------------------------------------------------------

# 5. Delete Task

## Request

``` http
DELETE /api/tasks/{uuid}/
```

## Response

``` http
204 No Content
```

## Rules

Для MVP используется физическое удаление.

В будущей версии возможно перейти на Archive или soft delete.

## Side Effects

-   создаётся Timeline event `task.deleted`.

------------------------------------------------------------------------

# 6. Complete Task

## Request

``` http
POST /api/tasks/{uuid}/complete/
```

## Payload

Не требуется.

``` json
{}
```

## Response

``` http
200 OK
```

``` json
{
  "uuid": "2d6bd135-2bb1-493a-bae9-e4fd31f09a4c",
  "title": "Подготовить Tasks API Contract",
  "status": "completed",
  "completed_at": "2026-07-10T18:25:00+03:00"
}
```

Фактический ответ должен сохранять полный Task Object.

## Rules

-   статус становится `completed`;
-   `completed_at` устанавливается backend;
-   повторный вызов должен быть идемпотентным;
-   дополнительное подтверждение не требуется.

## Side Effects

-   Timeline event `task.completed`;
-   Home и Today обновляются.

------------------------------------------------------------------------

# 7. Reopen Task

## Request

``` http
POST /api/tasks/{uuid}/reopen/
```

## Payload

``` json
{
  "status": "inbox"
}
```

Допустимые значения:

``` text
inbox
planned
today
in_progress
```

## Response

``` http
200 OK
```

## Rules

-   `completed_at` очищается;
-   действие должно быть явным;
-   обычный PATCH не должен случайно переоткрывать задачу.

## Side Effects

-   Timeline event `task.updated`.

------------------------------------------------------------------------

# 8. Move to Today

## Request

``` http
POST /api/tasks/{uuid}/move-to-today/
```

## Payload

Не требуется.

``` json
{}
```

## Response

``` http
200 OK
```

## Rules

-   статус становится `today`;
-   `due_date` становится текущей локальной датой пользователя;
-   выполненную задачу нельзя перенести без `reopen`.

## Side Effects

-   Timeline event `task.moved_to_today`;
-   Home Today counter обновляется.

------------------------------------------------------------------------

# 9. Move to Tomorrow

## Request

``` http
POST /api/tasks/{uuid}/move-to-tomorrow/
```

## Payload

Не требуется.

``` json
{}
```

## Response

``` http
200 OK
```

## Rules

-   статус становится `planned`;
-   `due_date` становится завтрашней локальной датой пользователя;
-   формулировки UI должны быть нейтральными.

## Side Effects

-   Timeline event `task.updated`.

------------------------------------------------------------------------

# 10. Cancel Task

## Request

``` http
POST /api/tasks/{uuid}/cancel/
```

## Payload

``` json
{
  "reason": ""
}
```

`reason` необязателен и не входит в модель MVP, если не принято
отдельное решение.

## Response

``` http
200 OK
```

## Rules

-   статус становится `cancelled`;
-   `completed_at` остаётся `null`.

## Side Effects

-   Timeline event `task.updated`.

------------------------------------------------------------------------

# 11. Task Summary

## Request

``` http
GET /api/tasks/summary/
```

## Response

``` json
{
  "inbox": 4,
  "today": 3,
  "overdue": 1,
  "completed_today": 5
}
```

## Назначение

Используется для:

-   Home Dashboard;
-   sidebar counters;
-   Tasks overview.

------------------------------------------------------------------------

# 12. Today Tasks

## Request

``` http
GET /api/tasks/today/
```

## Response

``` json
{
  "overdue": [],
  "focus": null,
  "tasks": [],
  "completed": []
}
```

## Rules

-   `overdue` содержит незавершённые задачи с датой раньше сегодня;
-   `tasks` содержит задачи на текущую дату;
-   `completed` содержит завершённые сегодня;
-   `focus` пока может быть `null`.

------------------------------------------------------------------------

# 13. Upcoming Tasks

## Request

``` http
GET /api/tasks/upcoming/
```

## Query Parameters

``` text
days
```

Пример:

``` http
GET /api/tasks/upcoming/?days=14
```

## Response

``` json
{
  "days": [
    {
      "date": "2026-07-11",
      "tasks": []
    },
    {
      "date": "2026-07-12",
      "tasks": []
    }
  ]
}
```

------------------------------------------------------------------------

# Error Contract

## Validation Error

``` http
400 Bad Request
```

``` json
{
  "title": [
    "Это поле обязательно."
  ]
}
```

## Authentication Required

``` http
403 Forbidden
```

или `401 Unauthorized`, если проект позже перейдёт на JWT.

## Not Found

``` http
404 Not Found
```

``` json
{
  "detail": "Страница не найдена."
}
```

------------------------------------------------------------------------

# Ordering Rules

## Inbox

``` text
priority desc
created_at desc
```

## Today

``` text
overdue first
priority desc
due_date asc
created_at asc
```

## Completed

``` text
completed_at desc
```

------------------------------------------------------------------------

# Security Rules

-   пользователь видит только собственные задачи;
-   пользователь может связать задачу только со своей целью;
-   UUID чужой задачи возвращает 404;
-   client не управляет `user`;
-   client не управляет `completed_at`;
-   все изменения проходят через Service Layer.

------------------------------------------------------------------------

# Timeline Events

``` text
task.created
task.updated
task.completed
task.deleted
task.moved_to_today
task.overdue
```

## Minimum Payload

``` json
{
  "task_uuid": "2d6bd135-2bb1-493a-bae9-e4fd31f09a4c",
  "status": "today",
  "priority": "high"
}
```

------------------------------------------------------------------------

# API Versioning

В MVP endpoint'ы находятся под:

``` text
/api/tasks/
```

Если позже понадобится публичное версионирование:

``` text
/api/v1/tasks/
```

Переход не должен влиять на внутренние сервисы.

------------------------------------------------------------------------

# MVP Endpoint Map

``` text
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

------------------------------------------------------------------------

# Definition of Done

API Contract считается утверждённым, когда:

-   JSON-схемы согласованы с UX Flow;
-   frontend может работать без знания Django-моделей;
-   доменные действия выделены в отдельные endpoint'ы;
-   правила изоляции пользователей зафиксированы;
-   контракт покрывает Inbox, Today, Upcoming и Completed;
-   контракт можно использовать как основу для DRF serializers, views и
    тестов.
