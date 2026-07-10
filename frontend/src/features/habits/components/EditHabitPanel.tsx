import { useEffect } from "react";
import { X } from "lucide-react";

import { useUpdateHabit } from "../hooks";
import type { Habit } from "../types";
import { HabitForm } from "./HabitForm";

interface EditHabitPanelProps {
  habit: Habit | null;
  isOpen: boolean;
  onClose: () => void;
  onUpdated: () => void;
}

export function EditHabitPanel({
  habit,
  isOpen,
  onClose,
  onUpdated,
}: EditHabitPanelProps) {
  const updateMutation = useUpdateHabit(habit?.uuid ?? "");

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

  if (!isOpen || !habit) {
    return null;
  }

  return (
    <div className="fixed inset-0 z-[60]">
      <button
        aria-label="Закрыть редактирование привычки"
        className="absolute inset-0 bg-slate-950/40 backdrop-blur-sm"
        onClick={onClose}
        type="button"
      />

      <section
        aria-labelledby="edit-habit-title"
        aria-modal="true"
        className="absolute inset-x-0 bottom-0 max-h-[94vh] overflow-y-auto rounded-t-[2rem] bg-white p-5 shadow-2xl sm:inset-y-0 sm:left-auto sm:w-[460px] sm:max-h-none sm:rounded-none sm:p-7"
        role="dialog"
      >
        <header className="flex items-start justify-between gap-4">
          <div>
            <p className="text-sm font-medium text-slate-500">
              Habits
            </p>

            <h2
              className="mt-1 text-2xl font-semibold tracking-tight text-slate-950"
              id="edit-habit-title"
            >
              Редактирование привычки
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

        <HabitForm
          error={updateMutation.error}
          initialValues={{
            title: habit.title,
            description: habit.description,
            habit_type: habit.habit_type,
            schedule_type: habit.schedule_type,
            custom_days: habit.custom_days,
            target_value: habit.target_value,
            unit: habit.unit,
          }}
          isPending={updateMutation.isPending}
          onCancel={onClose}
          onSubmit={async (values) => {
            await updateMutation.mutateAsync(values);
            onUpdated();
          }}
          pendingLabel="Сохраняем…"
          submitLabel="Сохранить"
        />
      </section>
    </div>
  );
}
