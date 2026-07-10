# Tasks v0.1 — Release Candidate Acceptance

## Статус

EPIC-002 — Final Acceptance

---

## 1. Backend Quality Gate

Выполнить:

```powershell
docker compose exec backend ruff check backend
docker compose exec backend ruff format backend
docker compose exec backend sh -c "cd backend && pytest"
```

Ожидаемый результат:

- Ruff без ошибок;
- форматирование не меняет файлы;
- все pytest проходят;
- нет ошибок миграций;
- нет предупреждений о неиспользуемых импортов.

---

## 2. Frontend Quality Gate

Выполнить:

```powershell
docker compose exec frontend npm run lint
docker compose exec frontend npm run build
docker compose exec frontend npm run test
```

Ожидаемый результат:

- ESLint без ошибок и warning;
- TypeScript build проходит;
- Vite build проходит;
- Vitest проходит.

---

## 3. Создание задачи

### Из Home

1. Открыть Home.
2. Нажать `Быстро добавить`.
3. Выбрать `Новая задача`.
4. Заполнить название.
5. Создать задачу.

Ожидаемо:

- панель закрывается;
- задача появляется в Inbox;
- Home обновляется;
- Timeline получает `task.created`.

### Из Inbox

1. Открыть `/tasks/inbox`.
2. Нажать `Новая задача`.
3. Создать задачу.

Ожидаемо:

- задача появляется в Inbox без перезагрузки страницы;
- появляется корректное состояние списка.

### Из Today

1. Открыть `/tasks/today`.
2. Нажать `Новая задача`.
3. Создать задачу.

Ожидаемо:

- задача появляется в блоке `На сегодня`;
- Home обновляет счётчик;
- появляется toast.

---

## 4. Inbox Flow

1. Создать задачу без даты.
2. Убедиться, что она находится в Inbox.
3. Нажать `Сегодня`.

Ожидаемо:

- задача исчезает из Inbox;
- появляется в Today;
- due_date становится сегодняшней датой;
- Timeline получает `task.moved_to_today`.

---

## 5. Today Flow

1. Открыть Today.
2. Завершить активную задачу.

Ожидаемо:

- задача мгновенно исчезает из активного списка;
- появляется в `Завершено сегодня`;
- появляется toast;
- Timeline получает `task.completed`;
- Home обновляет счётчик.

3. Перенести другую задачу на завтра.

Ожидаемо:

- задача исчезает из Today;
- появляется в Upcoming;
- статус становится `planned`;
- due_date становится завтрашней датой.

---

## 6. Task Details

1. Открыть задачу по клику на название.
2. Изменить:
   - название;
   - описание;
   - приоритет;
   - дату;
   - цель.
3. Сохранить.

Ожидаемо:

- изменения сохраняются;
- панель закрывается;
- список обновляется;
- Home обновляется;
- Timeline получает `task.updated`.

---

## 7. Goal Relation

1. Создать активную цель.
2. Открыть задачу.
3. Выбрать цель.
4. Сохранить.

Ожидаемо:

- цель отображается в строке задачи;
- `goal_uuid` сохраняется;
- чужую цель выбрать невозможно.

5. Выбрать `Без связи с целью`.

Ожидаемо:

- связь удаляется;
- задача остаётся доступной.

---

## 8. Cancel Flow

1. Открыть активную задачу.
2. Нажать `Отменить задачу`.

Ожидаемо:

- задача исчезает из активных списков;
- статус становится `cancelled`;
- completed_at остаётся null;
- появляется toast.

---

## 9. Delete Flow

1. Создать тестовую задачу.
2. Открыть детали.
3. Нажать `Удалить задачу`.
4. Подтвердить удаление.

Ожидаемо:

- задача удаляется;
- панель закрывается;
- список обновляется;
- Timeline получает `task.deleted`.

---

## 10. Completed and Reopen

1. Открыть Completed.
2. Открыть завершённую задачу.
3. Нажать `Вернуть в Inbox`.

Ожидаемо:

- задача исчезает из Completed;
- появляется в Inbox;
- status становится `inbox`;
- completed_at очищается;
- Timeline получает `task.updated`.

---

## 11. Domain Rules

Проверить через API или Swagger.

### PATCH completed

```http
PATCH /api/tasks/{uuid}/
```

```json
{
  "status": "completed"
}
```

Ожидаемо:

```text
400 Bad Request
```

### PATCH cancelled

```json
{
  "status": "cancelled"
}
```

Ожидаемо:

```text
400 Bad Request
```

### Complete action

```http
POST /api/tasks/{uuid}/complete/
```

Ожидаемо:

```text
200 OK
```

Повторный вызов не создаёт второй Timeline event.

---

## 12. User Isolation

1. Создать задачу под первым пользователем.
2. Войти под вторым пользователем.
3. Попробовать открыть UUID задачи первого пользователя.

Ожидаемо:

```text
404 Not Found
```

Второй пользователь не видит чужие задачи в списках, summary, Today и Upcoming.

---

## 13. Responsive UX

Проверить desktop и mobile.

Ожидаемо:

- sidebar работает;
- mobile menu закрывается;
- Create Task и Task Details открываются полноэкранно на мобильном;
- нет горизонтального скролла;
- кнопки доступны без hover;
- Escape закрывает панели на desktop;
- фон не прокручивается при открытой панели.

---

## 14. Browser Navigation

Проверить:

- переходы через sidebar;
- Back;
- Forward;
- прямое открытие URL;
- обновление страницы на `/tasks/today`;
- сохранение авторизации.

Ожидаемо:

- маршруты восстанавливаются корректно;
- 404 frontend не появляется;
- session сохраняется.

---

## 15. Acceptance Result

EPIC-002 считается принятым, если:

- backend quality gate зелёный;
- frontend quality gate зелёный;
- все сценарии выше проходят;
- нет критических ошибок;
- нет потери пользовательских данных;
- Tasks интегрирован с Home, Goals и Timeline.

---

## Release Decision

После успешной проверки зафиксировать:

```text
EPIC-002 Tasks — Release Candidate Approved
```

Коммит:

```powershell
git add docs/releases/tasks-v0.1.md docs/acceptance/tasks-v0.1-acceptance.md
git commit -m "docs(tasks): approve v0.1 release candidate"
```
