# Complete Habit API

## Endpoint

```http
POST /api/habits/{uuid}/complete/
```

Тело запроса не требуется.

## Первый вызов за день

```text
201 Created
```

## Повторный вызов за тот же день

```text
200 OK
```

Повторный вызов не создаёт вторую запись.

## Response

```json
{
  "uuid": "entry-uuid",
  "habit_uuid": "habit-uuid",
  "date": "2026-07-10",
  "completed": true,
  "completed_at": "2026-07-10T18:30:00+03:00",
  "created_at": "2026-07-10T18:30:00+03:00"
}
```

## Domain rule

Для одной привычки допускается только одна запись на дату.
