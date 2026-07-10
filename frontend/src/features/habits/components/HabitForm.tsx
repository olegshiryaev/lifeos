import { useState } from "react";
import { LoaderCircle } from "lucide-react";

import { ApiError } from "@/lib/api";

import type {
  HabitFormValues,
  HabitScheduleType,
  HabitType,
} from "../types";

interface HabitFormProps {
  initialValues?: HabitFormValues;
  isPending: boolean;
  error: unknown;
  submitLabel: string;
  pendingLabel: string;
  onCancel: () => void;
  onSubmit: (values: HabitFormValues) => Promise<void>;
}

const defaultValues: HabitFormValues = {
  title: "",
  description: "",
  habit_type: "boolean",
  schedule_type: "every_day",
  custom_days: [],
  target_value: null,
  unit: "",
};

const weekdayOptions = [
  { value: 1, label: "Пн" },
  { value: 2, label: "Вт" },
  { value: 3, label: "Ср" },
  { value: 4, label: "Чт" },
  { value: 5, label: "Пт" },
  { value: 6, label: "Сб" },
  { value: 7, label: "Вс" },
];

function getErrorMessage(error: unknown): string {
  if (!(error instanceof ApiError)) {
    return "Не удалось сохранить привычку.";
  }

  if (!error.payload || typeof error.payload !== "object") {
    return "Не удалось сохранить привычку.";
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

    if (value && typeof value === "object") {
      return Object.values(value).flatMap((nested) =>
        Array.isArray(nested)
          ? nested.filter(
              (item): item is string =>
                typeof item === "string",
            )
          : typeof nested === "string"
            ? [nested]
            : [],
      );
    }

    return [];
  });

  return messages[0] ?? "Не удалось сохранить привычку.";
}

export function HabitForm({
  initialValues = defaultValues,
  isPending,
  error,
  submitLabel,
  pendingLabel,
  onCancel,
  onSubmit,
}: HabitFormProps) {
  const [title, setTitle] = useState(initialValues.title);
  const [description, setDescription] = useState(
    initialValues.description,
  );
  const [habitType, setHabitType] = useState<HabitType>(
    initialValues.habit_type,
  );
  const [scheduleType, setScheduleType] =
    useState<HabitScheduleType>(
      initialValues.schedule_type,
    );
  const [customDays, setCustomDays] = useState<number[]>(
    initialValues.custom_days,
  );
  const [targetValue, setTargetValue] = useState(
    initialValues.target_value ?? "",
  );
  const [unit, setUnit] = useState(initialValues.unit);

  const needsTarget = habitType !== "boolean";

  function toggleDay(day: number) {
    setCustomDays((currentDays) =>
      currentDays.includes(day)
        ? currentDays.filter(
            (currentDay) => currentDay !== day,
          )
        : [...currentDays, day].sort(),
    );
  }

  async function handleSubmit(
    event: React.FormEvent<HTMLFormElement>,
  ) {
    event.preventDefault();

    await onSubmit({
      title: title.trim(),
      description: description.trim(),
      habit_type: habitType,
      schedule_type: scheduleType,
      custom_days:
        scheduleType === "custom" ? customDays : [],
      target_value:
        needsTarget && targetValue ? targetValue : null,
      unit: needsTarget ? unit.trim() : "",
    });
  }

  return (
    <form className="mt-8 space-y-5" onSubmit={handleSubmit}>
      <label className="block">
        <span className="mb-2 block text-sm font-medium text-slate-700">
          Название
        </span>

        <input
          autoFocus
          className="w-full rounded-2xl border border-slate-200 px-4 py-3 text-sm outline-none transition focus:border-slate-400"
          maxLength={255}
          onChange={(event) => setTitle(event.target.value)}
          placeholder="Например, выпить витамин D"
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
          className="min-h-24 w-full resize-y rounded-2xl border border-slate-200 px-4 py-3 text-sm outline-none transition focus:border-slate-400"
          onChange={(event) =>
            setDescription(event.target.value)
          }
          placeholder="Необязательный контекст"
          value={description}
        />
      </label>

      <label className="block">
        <span className="mb-2 block text-sm font-medium text-slate-700">
          Тип
        </span>

        <select
          className="w-full rounded-2xl border border-slate-200 bg-white px-4 py-3 text-sm outline-none transition focus:border-slate-400"
          onChange={(event) =>
            setHabitType(event.target.value as HabitType)
          }
          value={habitType}
        >
          <option value="boolean">Да / нет</option>
          <option value="counter">Счётчик</option>
          <option value="number">Числовое значение</option>
          <option value="duration">Длительность</option>
          <option value="rating">Оценка</option>
        </select>
      </label>

      {needsTarget && (
        <div className="grid gap-4 sm:grid-cols-2">
          <label className="block">
            <span className="mb-2 block text-sm font-medium text-slate-700">
              Цель
            </span>

            <input
              className="w-full rounded-2xl border border-slate-200 px-4 py-3 text-sm outline-none transition focus:border-slate-400"
              min="0"
              onChange={(event) =>
                setTargetValue(event.target.value)
              }
              required
              step="0.01"
              type="number"
              value={targetValue}
            />
          </label>

          <label className="block">
            <span className="mb-2 block text-sm font-medium text-slate-700">
              Единица
            </span>

            <input
              className="w-full rounded-2xl border border-slate-200 px-4 py-3 text-sm outline-none transition focus:border-slate-400"
              maxLength={32}
              onChange={(event) => setUnit(event.target.value)}
              placeholder="мин, кг, стаканов"
              type="text"
              value={unit}
            />
          </label>
        </div>
      )}

      <label className="block">
        <span className="mb-2 block text-sm font-medium text-slate-700">
          Расписание
        </span>

        <select
          className="w-full rounded-2xl border border-slate-200 bg-white px-4 py-3 text-sm outline-none transition focus:border-slate-400"
          onChange={(event) =>
            setScheduleType(
              event.target.value as HabitScheduleType,
            )
          }
          value={scheduleType}
        >
          <option value="every_day">Каждый день</option>
          <option value="weekdays">По будням</option>
          <option value="custom">По выбранным дням</option>
        </select>
      </label>

      {scheduleType === "custom" && (
        <fieldset>
          <legend className="mb-2 text-sm font-medium text-slate-700">
            Дни недели
          </legend>

          <div className="grid grid-cols-7 gap-2">
            {weekdayOptions.map((day) => {
              const isSelected = customDays.includes(day.value);

              return (
                <button
                  className={[
                    "rounded-xl border px-2 py-2 text-xs font-semibold transition",
                    isSelected
                      ? "border-slate-950 bg-slate-950 text-white"
                      : "border-slate-200 bg-white text-slate-600",
                  ].join(" ")}
                  key={day.value}
                  onClick={() => toggleDay(day.value)}
                  type="button"
                >
                  {day.label}
                </button>
              );
            })}
          </div>
        </fieldset>
      )}

      {Boolean(error) && (
        <div
          className="rounded-2xl bg-red-50 px-4 py-3 text-sm text-red-700"
          role="alert"
        >
          {getErrorMessage(error)}
        </div>
      )}

      <div className="flex flex-col-reverse gap-3 pt-2 sm:flex-row sm:justify-end">
        <button
          className="rounded-2xl border border-slate-200 px-4 py-3 text-sm font-semibold text-slate-700"
          disabled={isPending}
          onClick={onCancel}
          type="button"
        >
          Отмена
        </button>

        <button
          className="inline-flex items-center justify-center gap-2 rounded-2xl bg-slate-950 px-4 py-3 text-sm font-semibold text-white disabled:opacity-60"
          disabled={
            isPending ||
            !title.trim() ||
            (scheduleType === "custom" &&
              customDays.length === 0) ||
            (needsTarget && !targetValue)
          }
          type="submit"
        >
          {isPending && (
            <LoaderCircle className="animate-spin" size={18} />
          )}

          {isPending ? pendingLabel : submitLabel}
        </button>
      </div>
    </form>
  );
}
