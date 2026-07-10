import {
  CheckCircle2,
  Circle,
  LoaderCircle,
} from "lucide-react";

import { useCompleteHabit } from "../hooks";
import type { Habit } from "../types";

interface HabitListProps {
  habits: Habit[];
  onHabitOpen?: (habit: Habit) => void;
  onCompleted?: () => void;
}

const habitTypeLabels = {
  boolean: "Да / нет",
  counter: "Счётчик",
  number: "Число",
  duration: "Длительность",
  rating: "Оценка",
};

const scheduleLabels = {
  every_day: "Каждый день",
  weekdays: "По будням",
  custom: "По выбранным дням",
};

export function HabitList({
  habits,
  onHabitOpen,
  onCompleted,
}: HabitListProps) {
  const completeMutation = useCompleteHabit();

  if (!habits.length) {
    return (
      <section className="rounded-3xl border border-dashed border-slate-300 bg-white p-10 text-center">
        <p className="font-semibold text-slate-800">
          Привычек пока нет
        </p>
        <p className="mt-2 text-sm leading-6 text-slate-500">
          Создай первую привычку, которую хочешь поддерживать регулярно.
        </p>
      </section>
    );
  }

  return (
    <section className="overflow-hidden rounded-3xl border border-slate-200 bg-white shadow-card">
      {habits.map((habit) => {
        const isCompleting =
          completeMutation.isPending &&
          completeMutation.variables === habit.uuid;

        return (
          <article
            className="flex items-start gap-4 border-b border-slate-100 p-5 last:border-0"
            key={habit.uuid}
          >
            <button
              aria-label={`Выполнить привычку: ${habit.title}`}
              className={[
                "mt-0.5 shrink-0 transition",
                habit.completed_today
                  ? "cursor-default text-emerald-500"
                  : "text-slate-300 hover:text-emerald-500",
              ].join(" ")}
              disabled={
                isCompleting || habit.completed_today
              }
              onClick={() =>
                completeMutation.mutate(habit.uuid, {
                  onSuccess: () => onCompleted?.(),
                })
              }
              type="button"
            >
              {isCompleting ? (
                <LoaderCircle
                  className="animate-spin"
                  size={22}
                />
              ) : habit.completed_today ? (
                <CheckCircle2 size={22} />
              ) : (
                <Circle size={22} />
              )}
            </button>

            <button
              className="min-w-0 flex-1 text-left"
              onClick={() => onHabitOpen?.(habit)}
              type="button"
            >
              <div className="flex items-start justify-between gap-4">
                <div className="min-w-0">
                  <h2
                    className={[
                      "font-semibold",
                      habit.completed_today
                        ? "text-slate-400"
                        : "text-slate-900",
                    ].join(" ")}
                  >
                    {habit.title}
                  </h2>

                  {habit.description && (
                    <p className="mt-1 text-sm leading-6 text-slate-500">
                      {habit.description}
                    </p>
                  )}
                </div>

                <span className="shrink-0 rounded-full bg-slate-100 px-3 py-1 text-xs font-medium text-slate-600">
                  {habitTypeLabels[habit.habit_type]}
                </span>
              </div>

              <div className="mt-4 flex flex-wrap gap-3 text-xs text-slate-400">
                <span>
                  {scheduleLabels[habit.schedule_type]}
                </span>

                {habit.target_value && (
                  <span>
                    Цель: {habit.target_value}
                    {habit.unit ? ` ${habit.unit}` : ""}
                  </span>
                )}

                {habit.completed_today && (
                  <span className="font-medium text-emerald-600">
                    Выполнено сегодня
                  </span>
                )}
              </div>
            </button>
          </article>
        );
      })}
    </section>
  );
}
