import { useState } from "react";
import {
  CalendarDays,
  LoaderCircle,
} from "lucide-react";

import { ApiError } from "@/lib/api";

import { useCreateTask } from "../mutations";
import type {
  CreateTaskPayload,
  TaskPriority,
  TaskStatus,
} from "../types";

interface CreateTaskFormProps {
  initialStatus?: TaskStatus;
  onCancel: () => void;
  onSuccess: () => void;
}

function getErrorMessage(error: unknown): string {
  if (!(error instanceof ApiError)) {
    return "Не удалось создать задачу.";
  }

  if (!error.payload || typeof error.payload !== "object") {
    return "Не удалось создать задачу.";
  }

  const messages = Object.values(error.payload).flatMap((value) => {
    if (Array.isArray(value)) {
      return value.filter(
        (item): item is string => typeof item === "string",
      );
    }

    return typeof value === "string" ? [value] : [];
  });

  return messages[0] ?? "Не удалось создать задачу.";
}

export function CreateTaskForm({
  initialStatus = "inbox",
  onCancel,
  onSuccess,
}: CreateTaskFormProps) {
  const createTaskMutation = useCreateTask();

  const [title, setTitle] = useState("");
  const [description, setDescription] = useState("");
  const [priority, setPriority] =
    useState<TaskPriority>("medium");
  const [dueDate, setDueDate] = useState("");

  async function handleSubmit(
    event: React.FormEvent<HTMLFormElement>,
  ) {
    event.preventDefault();

    const payload: CreateTaskPayload = {
      title: title.trim(),
      description: description.trim(),
      priority,
      due_date: dueDate || null,
      status: initialStatus,
    };

    try {
      await createTaskMutation.mutateAsync(payload);
      onSuccess();
    } catch {
      // Ошибка отображается через mutation state.
    }
  }

  return (
    <form className="mt-8 space-y-5" onSubmit={handleSubmit}>
      <label className="block">
        <span className="mb-2 block text-sm font-medium text-slate-700">
          Название задачи
        </span>

        <input
          autoFocus
          className="w-full rounded-2xl border border-slate-200 bg-white px-4 py-3 text-sm outline-none transition focus:border-slate-400"
          maxLength={255}
          onChange={(event) => setTitle(event.target.value)}
          placeholder="Например, отправить отчёт"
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
          className="min-h-28 w-full resize-y rounded-2xl border border-slate-200 bg-white px-4 py-3 text-sm outline-none transition focus:border-slate-400"
          onChange={(event) => setDescription(event.target.value)}
          placeholder="Дополнительный контекст"
          value={description}
        />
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

        <div className="flex items-center gap-3 rounded-2xl border border-slate-200 bg-white px-4 focus-within:border-slate-400">
          <CalendarDays className="text-slate-400" size={18} />

          <input
            className="min-w-0 flex-1 border-0 bg-transparent py-3 text-sm outline-none"
            onChange={(event) => setDueDate(event.target.value)}
            type="date"
            value={dueDate}
          />
        </div>
      </label>

      {createTaskMutation.isError && (
        <div
          className="rounded-2xl bg-red-50 px-4 py-3 text-sm text-red-700"
          role="alert"
        >
          {getErrorMessage(createTaskMutation.error)}
        </div>
      )}

      <div className="flex flex-col-reverse gap-3 pt-2 sm:flex-row sm:justify-end">
        <button
          className="rounded-2xl border border-slate-200 px-4 py-3 text-sm font-semibold text-slate-700"
          disabled={createTaskMutation.isPending}
          onClick={onCancel}
          type="button"
        >
          Отмена
        </button>

        <button
          className="inline-flex items-center justify-center gap-2 rounded-2xl bg-slate-950 px-4 py-3 text-sm font-semibold text-white disabled:opacity-60"
          disabled={
            createTaskMutation.isPending || !title.trim()
          }
          type="submit"
        >
          {createTaskMutation.isPending && (
            <LoaderCircle className="animate-spin" size={18} />
          )}

          {createTaskMutation.isPending
            ? "Создаём…"
            : "Создать задачу"}
        </button>
      </div>
    </form>
  );
}
