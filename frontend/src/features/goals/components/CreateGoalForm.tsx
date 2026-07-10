import { useState } from "react";
import { CalendarDays, LoaderCircle } from "lucide-react";

import { ApiError } from "@/lib/api";

import type {
  CreateGoalPayload,
  GoalCategory,
} from "../types";
import { useCreateGoal } from "../useCreateGoal";

interface CreateGoalFormProps {
  onCancel: () => void;
  onSuccess: () => void;
}

interface CategoryOption {
  value: GoalCategory;
  label: string;
}

const categoryOptions: CategoryOption[] = [
  { value: "health", label: "Здоровье" },
  { value: "finance", label: "Финансы" },
  { value: "work", label: "Работа" },
  { value: "education", label: "Обучение" },
  { value: "relationships", label: "Отношения" },
  { value: "home", label: "Дом" },
  { value: "other", label: "Другое" },
];

function getApiErrorMessage(error: unknown): string {
  if (!(error instanceof ApiError)) {
    return "Не удалось создать цель. Попробуй ещё раз.";
  }

  if (!error.payload || typeof error.payload !== "object") {
    return "Не удалось создать цель. Попробуй ещё раз.";
  }

  const messages = Object.values(error.payload).flatMap((value) => {
    if (Array.isArray(value)) {
      return value.filter(
        (item): item is string => typeof item === "string",
      );
    }

    if (typeof value === "string") {
      return [value];
    }

    return [];
  });

  return messages[0] ?? "Не удалось создать цель. Попробуй ещё раз.";
}

export function CreateGoalForm({
  onCancel,
  onSuccess,
}: CreateGoalFormProps) {
  const createGoalMutation = useCreateGoal();

  const [title, setTitle] = useState("");
  const [description, setDescription] = useState("");
  const [category, setCategory] = useState<GoalCategory>("other");
  const [deadline, setDeadline] = useState("");

  async function handleSubmit(
    event: React.FormEvent<HTMLFormElement>,
  ) {
    event.preventDefault();

    const payload: CreateGoalPayload = {
      title: title.trim(),
      description: description.trim(),
      category,
      deadline: deadline || null,
    };

    try {
      await createGoalMutation.mutateAsync(payload);
      onSuccess();
    } catch {
      // Mutation state renders the API error below.
    }
  }

  return (
    <form className="mt-8 space-y-5" onSubmit={handleSubmit}>
      <label className="block">
        <span className="mb-2 block text-sm font-medium text-slate-700">
          Название цели
        </span>

        <input
          autoFocus
          className="w-full rounded-2xl border border-slate-200 bg-white px-4 py-3 text-sm text-slate-950 outline-none transition placeholder:text-slate-400 focus:border-slate-400"
          maxLength={255}
          onChange={(event) => setTitle(event.target.value)}
          placeholder="Например, набрать 75 кг"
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
          className="min-h-28 w-full resize-y rounded-2xl border border-slate-200 bg-white px-4 py-3 text-sm text-slate-950 outline-none transition placeholder:text-slate-400 focus:border-slate-400"
          onChange={(event) => setDescription(event.target.value)}
          placeholder="Зачем тебе эта цель и что будет означать успех?"
          value={description}
        />
      </label>

      <label className="block">
        <span className="mb-2 block text-sm font-medium text-slate-700">
          Категория
        </span>

        <select
          className="w-full rounded-2xl border border-slate-200 bg-white px-4 py-3 text-sm text-slate-950 outline-none transition focus:border-slate-400"
          onChange={(event) =>
            setCategory(event.target.value as GoalCategory)
          }
          value={category}
        >
          {categoryOptions.map((option) => (
            <option key={option.value} value={option.value}>
              {option.label}
            </option>
          ))}
        </select>
      </label>

      <label className="block">
        <span className="mb-2 block text-sm font-medium text-slate-700">
          Дедлайн
        </span>

        <div className="flex items-center gap-3 rounded-2xl border border-slate-200 bg-white px-4 transition focus-within:border-slate-400">
          <CalendarDays className="text-slate-400" size={18} />

          <input
            className="min-w-0 flex-1 border-0 bg-transparent py-3 text-sm text-slate-950 outline-none"
            onChange={(event) => setDeadline(event.target.value)}
            type="date"
            value={deadline}
          />
        </div>
      </label>

      {createGoalMutation.isError && (
        <div
          aria-live="polite"
          className="rounded-2xl bg-red-50 px-4 py-3 text-sm text-red-700"
          role="alert"
        >
          {getApiErrorMessage(createGoalMutation.error)}
        </div>
      )}

      <div className="flex flex-col-reverse gap-3 pt-2 sm:flex-row sm:justify-end">
        <button
          className="rounded-2xl border border-slate-200 px-4 py-3 text-sm font-semibold text-slate-700 transition hover:bg-slate-50"
          disabled={createGoalMutation.isPending}
          onClick={onCancel}
          type="button"
        >
          Отмена
        </button>

        <button
          className="inline-flex items-center justify-center gap-2 rounded-2xl bg-slate-950 px-4 py-3 text-sm font-semibold text-white transition hover:bg-slate-800 disabled:cursor-not-allowed disabled:opacity-60"
          disabled={createGoalMutation.isPending || !title.trim()}
          type="submit"
        >
          {createGoalMutation.isPending && (
            <LoaderCircle className="animate-spin" size={18} />
          )}

          {createGoalMutation.isPending
            ? "Создаём…"
            : "Создать цель"}
        </button>
      </div>
    </form>
  );
}
