# Today Habits API

## Endpoint

```http
GET /api/habits/today/
```

## Response

```json
{
  "date": "2026-07-10",
  "total": 3,
  "completed": 1,
  "remaining": 2,
  "completion_rate": 33,
  "habits": []
}
```

## Scheduling rules

- `every_day` — каждый день;
- `weekdays` — понедельник–пятница;
- `custom` — только выбранные ISO-дни недели;
- неактивные привычки не возвращаются;
- пользователь видит только собственные привычки.
