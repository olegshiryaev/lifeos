import { useEffect, useState } from "react";
import { CirclePlus } from "lucide-react";

import { Toast } from "@/components/Toast";

import { CreateHabitPanel } from "../components/CreateHabitPanel";
import { EditHabitPanel } from "../components/EditHabitPanel";
import { HabitList } from "../components/HabitList";
import { useHabits } from "../hooks";
import type { Habit } from "../types";

export function HabitsPage() {
  const [isCreateOpen, setIsCreateOpen] = useState(false);
  const [selectedHabit, setSelectedHabit] =
    useState<Habit | null>(null);
  const [successMessage, setSuccessMessage] = useState<
    string | null
  >(null);

  const habitsQuery = useHabits();

  useEffect(() => {
    if (!successMessage) {
      return;
    }

    const timeoutId = window.setTimeout(() => {
      setSuccessMessage(null);
    }, 3000);

    return () => window.clearTimeout(timeoutId);
  }, [successMessage]);

  return (
    <>
      <main className="px-4 py-8 sm:px-6 lg:px-8">
        <div className="mx-auto max-w-5xl">
          <header className="mb-8 flex flex-col gap-5 sm:flex-row sm:items-end sm:justify-between">
            <div>
              <p className="text-sm font-medium text-slate-500">
                Habits
              </p>

              <h1 className="mt-2 text-3xl font-semibold tracking-tight text-slate-950">
                Привычки
              </h1>

              <p className="mt-2 max-w-2xl text-sm leading-6 text-slate-500">
                Регулярные действия и измерения, которые помогают двигаться к целям.
              </p>
            </div>

            <button
              className="inline-flex items-center justify-center gap-2 rounded-2xl bg-slate-950 px-4 py-3 text-sm font-semibold text-white"
              onClick={() => setIsCreateOpen(true)}
              type="button"
            >
              <CirclePlus size={18} />
              Новая привычка
            </button>
          </header>

          {habitsQuery.isPending && (
            <section className="rounded-3xl border border-slate-200 bg-white p-10 text-center text-sm text-slate-500">
              Загружаем привычки…
            </section>
          )}

          {habitsQuery.isError && (
            <section className="rounded-3xl border border-red-100 bg-red-50 p-6">
              <p className="font-medium text-red-800">
                Не удалось загрузить привычки.
              </p>

              <button
                className="mt-4 rounded-xl bg-red-700 px-4 py-2 text-sm font-semibold text-white"
                onClick={() => habitsQuery.refetch()}
                type="button"
              >
                Повторить
              </button>
            </section>
          )}

          {habitsQuery.data && (
            <HabitList
              habits={habitsQuery.data.results}
              onCompleted={() =>
                setSuccessMessage(
                  "Привычка выполнена сегодня.",
                )
              }
              onHabitOpen={setSelectedHabit}
            />
          )}
        </div>
      </main>

      <CreateHabitPanel
        isOpen={isCreateOpen}
        onClose={() => setIsCreateOpen(false)}
        onCreated={() => {
          setIsCreateOpen(false);
          setSuccessMessage("Привычка создана.");
        }}
      />

      <EditHabitPanel
        habit={selectedHabit}
        isOpen={Boolean(selectedHabit)}
        onClose={() => setSelectedHabit(null)}
        onUpdated={() => {
          setSelectedHabit(null);
          setSuccessMessage("Привычка обновлена.");
        }}
      />

      {successMessage && (
        <Toast
          message={successMessage}
          onClose={() => setSuccessMessage(null)}
        />
      )}
    </>
  );
}
