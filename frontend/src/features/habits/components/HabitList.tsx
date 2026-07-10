import type { Habit } from "../types";

interface HabitListProps {
  habits: Habit[];
  onHabitOpen?: (habit: Habit) => void;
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
}: HabitListProps) {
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
      {habits.map((habit) => (
        <button
          className="block w-full border-b border-slate-100 p-5 text-left transition last:border-0 hover:bg-slate-50"
          key={habit.uuid}
          onClick={() => onHabitOpen?.(habit)}
          type="button"
        >
          <div className="flex items-start justify-between gap-4">
            <div className="min-w-0">
              <h2 className="font-semibold text-slate-900">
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
            <span>{scheduleLabels[habit.schedule_type]}</span>

            {habit.target_value && (
              <span>
                Цель: {habit.target_value}
                {habit.unit ? ` ${habit.unit}` : ""}
              </span>
            )}
          </div>
        </button>
      ))}
    </section>
  );
}
