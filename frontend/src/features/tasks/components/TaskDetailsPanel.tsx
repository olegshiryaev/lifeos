import { useEffect, useState } from "react";
import {
  CalendarDays,
  LoaderCircle,
  Trash2,
  X,
} from "lucide-react";

import { useActiveGoals } from "@/features/goals/hooks";
import { ApiError } from "@/lib/api";

import {
  useCancelTask,
  useDeleteTask,
  useReopenTask,
  useUpdateTask,
} from "../mutations";
import type {
  Task,
  TaskPriority,
  TaskStatus,
} from "../types";

interface TaskDetailsPanelProps {
  task: Task | null;
  isOpen: boolean;
  onClose: () => void;
  onSaved?: () => void;
  onCancelled?: () => void;
  onDeleted?: () => void;
}

function getErrorMessage(error: unknown): string {
  if (!(error instanceof ApiError)) {
    return "Не удалось выполнить действие.";
  }

  if (!error.payload || typeof error.payload !== "object") {
    return "Не удалось выполнить действие.";
  }

  const messages = Object.values(error.payload).flatMap((value) => {
    if (Array.isArray(value)) {
      return value.filter(
        (item): item is string => typeof item === "string",
      );
    }

    return typeof value === "string" ? [value] : [];
  });

  return messages[0] ?? "Не удалось выполнить действие.";
}

export function TaskDetailsPanel({
  task,
  isOpen,
  onClose,
  onSaved,
  onCancelled,
  onDeleted,
}: TaskDetailsPanelProps) {
  const [title, setTitle] = useState("");
  const [description, setDescription] = useState("");
  const [priority, setPriority] =
    useState<TaskPriority>("medium");
  const [status, setStatus] =
    useState<TaskStatus>("inbox");
  const [dueDate, setDueDate] = useState("");
  const [goalUuid, setGoalUuid] = useState("");
  const [confirmDelete, setConfirmDelete] = useState(false);

  const goalsQuery = useActiveGoals();
  const updateMutation = useUpdateTask(task?.uuid ?? "");
  const cancelMutation = useCancelTask();
  const deleteMutation = useDeleteTask();
  const reopenMutation = useReopenTask();

  useEffect(() => {
    if (!task) {
      return;
    }

    setTitle(task.title);
    setDescription(task.description);
    setPriority(task.priority);
    setStatus(task.status);
    setDueDate(task.due_date ?? "");
    setGoalUuid(task.goal?.uuid ?? "");
    setConfirmDelete(false);
  }, [task]);

  useEffect(() => {
    if (!isOpen) {
      return;
    }

    const previousOverflow = document.body.style.overflow;
    document.body.style.overflow = "hidden";

    function handleKeyDown(event: KeyboardEvent) {
      if (event.key === "Escape") {
        onClose();
      }
    }

    window.addEventListener("keydown", handleKeyDown);

    return () => {
      document.body.style.overflow = previousOverflow;
      window.removeEventListener("keydown", handleKeyDown);
    };
  }, [isOpen, onClose]);

  if (!isOpen || !task) {
    return null;
  }

  const currentTask = task;
  const isBusy =
    updateMutation.isPending ||
    cancelMutation.isPending ||
    deleteMutation.isPending ||
    reopenMutation.isPending;

  async function handleSubmit(
    event: React.FormEvent<HTMLFormElement>,
  ) {
    event.preventDefault();

    try {
      await updateMutation.mutateAsync({
        title: title.trim(),
        description: description.trim(),
        priority,
        status,
        due_date: dueDate || null,
        goal_uuid: goalUuid || null,
      });
      onSaved?.();
      onClose();
    } catch {
      // Ошибка отображается через mutation state.
    }
  }

  async function handleCancelTask() {
    try {
      await cancelMutation.mutateAsync(currentTask.uuid);
      onCancelled?.();
      onClose();
    } catch {
      // Ошибка отображается через mutation state.
    }
  }

  async function handleDeleteTask() {
    try {
      await deleteMutation.mutateAsync(currentTask.uuid);
      onDeleted?.();
      onClose();
    } catch {
      // Ошибка отображается через mutation state.
    }
  }

  async function handleReopenTask() {
    try {
      await reopenMutation.mutateAsync({
        taskUuid: currentTask.uuid,
        status: "inbox",
      });
      onSaved?.();
      onClose();
    } catch {
      // Ошибка отображается через mutation state.
    }
  }

  const actionError =
    updateMutation.error ??
    cancelMutation.error ??
    deleteMutation.error ??
    reopenMutation.error;

  return (
    <div className="fixed inset-0 z-[60]">
      <button
        aria-label="Закрыть детали задачи"
        className="absolute inset-0 bg-slate-950/40 backdrop-blur-sm"
        onClick={onClose}
        type="button"
      />

      <section
        aria-labelledby="task-details-title"
        aria-modal="true"
        className="absolute inset-x-0 bottom-0 max-h-[94vh] overflow-y-auto rounded-t-[2rem] bg-white p-5 shadow-2xl sm:inset-y-0 sm:left-auto sm:w-[480px] sm:max-h-none sm:rounded-none sm:p-7"
        role="dialog"
      >
        <header className="flex items-start justify-between gap-4">
          <div>
            <p className="text-sm font-medium text-slate-500">
              Task Details
            </p>

            <h2
              className="mt-1 text-2xl font-semibold tracking-tight text-slate-950"
              id="task-details-title"
            >
              Редактирование задачи
            </h2>
          </div>

          <button
            aria-label="Закрыть"
            className="rounded-xl p-2 text-slate-500 transition hover:bg-slate-100"
            onClick={onClose}
            type="button"
          >
            <X size={20} />
          </button>
        </header>

        <form className="mt-8 space-y-5" onSubmit={handleSubmit}>
          <label className="block">
            <span className="mb-2 block text-sm font-medium text-slate-700">
              Название
            </span>

            <input
              className="w-full rounded-2xl border border-slate-200 px-4 py-3 text-sm outline-none transition focus:border-slate-400"
              maxLength={255}
              onChange={(event) => setTitle(event.target.value)}
              required
              type="text"
              value={title}
            />
          </label>

          <label className="block">
            <span className="mb-2 block text-sm font-medium text-slate-700">
              Описание
            </span>

            <textarea
              className="min-h-32 w-full resize-y rounded-2xl border border-slate-200 px-4 py-3 text-sm outline-none transition focus:border-slate-400"
              onChange={(event) => setDescription(event.target.value)}
              value={description}
            />
          </label>

          <label className="block">
            <span className="mb-2 block text-sm font-medium text-slate-700">
              Цель
            </span>

            <select
              className="w-full rounded-2xl border border-slate-200 bg-white px-4 py-3 text-sm outline-none transition focus:border-slate-400"
              disabled={goalsQuery.isPending}
              onChange={(event) => setGoalUuid(event.target.value)}
              value={goalUuid}
            >
              <option value="">Без связи с целью</option>

              {goalsQuery.data?.results.map((goal) => (
                <option key={goal.uuid} value={goal.uuid}>
                  {goal.title}
                </option>
              ))}
            </select>

            {goalsQuery.isError && (
              <p className="mt-2 text-xs text-red-600">
                Не удалось загрузить список целей.
              </p>
            )}
          </label>

          <label className="block">
            <span className="mb-2 block text-sm font-medium text-slate-700">
              Статус
            </span>

            <select
              className="w-full rounded-2xl border border-slate-200 bg-white px-4 py-3 text-sm outline-none transition focus:border-slate-400"
              disabled={currentTask.status === "completed"}
              onChange={(event) =>
                setStatus(event.target.value as TaskStatus)
              }
              value={status}
            >
              <option value="inbox">Inbox</option>
              <option value="planned">Запланирована</option>
              <option value="today">Сегодня</option>
              <option value="in_progress">В работе</option>
              <option value="archived">В архиве</option>
            </select>

            {currentTask.status === "completed" && (
              <p className="mt-2 text-xs text-slate-500">
                Для завершённой задачи сначала используй действие
                «Вернуть в Inbox».
              </p>
            )}
          </label>

          <label className="block">
            <span className="mb-2 block text-sm font-medium text-slate-700">
              Приоритет
            </span>

            <select
              className="w-full rounded-2xl border border-slate-200 bg-white px-4 py-3 text-sm outline-none transition focus:border-slate-400"
              onChange={(event) =>
                setPriority(event.target.value as TaskPriority)
              }
              value={priority}
            >
              <option value="low">Низкий</option>
              <option value="medium">Средний</option>
              <option value="high">Высокий</option>
            </select>
          </label>

          <label className="block">
            <span className="mb-2 block text-sm font-medium text-slate-700">
              Дата
            </span>

            <div className="flex items-center gap-3 rounded-2xl border border-slate-200 px-4 focus-within:border-slate-400">
              <CalendarDays className="text-slate-400" size={18} />

              <input
                className="min-w-0 flex-1 border-0 bg-transparent py-3 text-sm outline-none"
                onChange={(event) => setDueDate(event.target.value)}
                type="date"
                value={dueDate}
              />
            </div>
          </label>

          {actionError && (
            <div
              className="rounded-2xl bg-red-50 px-4 py-3 text-sm text-red-700"
              role="alert"
            >
              {getErrorMessage(actionError)}
            </div>
          )}

          <div className="flex flex-col-reverse gap-3 pt-2 sm:flex-row sm:justify-end">
            <button
              className="rounded-2xl border border-slate-200 px-4 py-3 text-sm font-semibold text-slate-700"
              disabled={isBusy}
              onClick={onClose}
              type="button"
            >
              Закрыть
            </button>

            {currentTask.status !== "completed" && (
              <button
                className="inline-flex items-center justify-center gap-2 rounded-2xl bg-slate-950 px-4 py-3 text-sm font-semibold text-white disabled:opacity-60"
                disabled={isBusy || !title.trim()}
                type="submit"
              >
                {updateMutation.isPending && (
                  <LoaderCircle className="animate-spin" size={18} />
                )}
                Сохранить
              </button>
            )}
          </div>
        </form>

        <div className="mt-8 border-t border-slate-100 pt-6">
          <p className="text-sm font-semibold text-slate-900">
            Дополнительные действия
          </p>

          <div className="mt-3 space-y-3">
            {currentTask.status === "completed" && (
              <button
                className="w-full rounded-2xl border border-slate-200 px-4 py-3 text-left text-sm font-semibold text-slate-700 transition hover:bg-slate-50"
                disabled={isBusy}
                onClick={handleReopenTask}
                type="button"
              >
                {reopenMutation.isPending
                  ? "Возвращаем…"
                  : "Вернуть в Inbox"}
              </button>
            )}

            {currentTask.status !== "cancelled" &&
              currentTask.status !== "completed" && (
                <button
                  className="w-full rounded-2xl border border-slate-200 px-4 py-3 text-left text-sm font-semibold text-slate-700 transition hover:bg-slate-50"
                  disabled={isBusy}
                  onClick={handleCancelTask}
                  type="button"
                >
                  {cancelMutation.isPending
                    ? "Отменяем…"
                    : "Отменить задачу"}
                </button>
              )}

            {!confirmDelete ? (
              <button
                className="flex w-full items-center gap-3 rounded-2xl border border-red-100 px-4 py-3 text-left text-sm font-semibold text-red-700 transition hover:bg-red-50"
                disabled={isBusy}
                onClick={() => setConfirmDelete(true)}
                type="button"
              >
                <Trash2 size={18} />
                Удалить задачу
              </button>
            ) : (
              <div className="rounded-2xl border border-red-100 bg-red-50 p-4">
                <p className="text-sm font-medium text-red-800">
                  Удалить задачу без возможности восстановления?
                </p>

                <div className="mt-3 flex gap-3">
                  <button
                    className="rounded-xl border border-red-200 px-3 py-2 text-xs font-semibold text-red-700"
                    disabled={isBusy}
                    onClick={() => setConfirmDelete(false)}
                    type="button"
                  >
                    Нет
                  </button>

                  <button
                    className="rounded-xl bg-red-700 px-3 py-2 text-xs font-semibold text-white"
                    disabled={isBusy}
                    onClick={handleDeleteTask}
                    type="button"
                  >
                    {deleteMutation.isPending
                      ? "Удаляем…"
                      : "Да, удалить"}
                  </button>
                </div>
              </div>
            )}
          </div>
        </div>
      </section>
    </div>
  );
}
