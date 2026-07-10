import { HabitList } from "../components/HabitList";
import { useTodayHabits } from "../hooks";

export function TodayHabitsPage() {
  const todayQuery = useTodayHabits();

  if (todayQuery.isPending) {
    return (
      <main className="px-4 py-8 sm:px-6 lg:px-8">
        <section className="mx-auto max-w-5xl rounded-3xl border border-slate-200 bg-white p-10 text-center text-sm text-slate-500">
          Загружаем привычки на сегодня…
        </section>
      </main>
    );
  }

  if (todayQuery.isError) {
    return (
      <main className="px-4 py-8 sm:px-6 lg:px-8">
        <section className="mx-auto max-w-5xl rounded-3xl border border-red-100 bg-red-50 p-6">
          <p className="font-medium text-red-800">
            Не удалось загрузить привычки на сегодня.
          </p>

          <button
            className="mt-4 rounded-xl bg-red-700 px-4 py-2 text-sm font-semibold text-white"
            onClick={() => todayQuery.refetch()}
            type="button"
          >
            Повторить
          </button>
        </section>
      </main>
    );
  }

  const today = todayQuery.data;

  return (
    <main className="px-4 py-8 sm:px-6 lg:px-8">
      <div className="mx-auto max-w-5xl">
        <header className="mb-8">
          <p className="text-sm font-medium text-slate-500">
            Сегодня
          </p>

          <h1 className="mt-2 text-3xl font-semibold tracking-tight text-slate-950">
            Привычки на сегодня
          </h1>

          <p className="mt-2 text-sm text-slate-500">
            Выполнено {today.completed} из {today.total}
          </p>

          <div className="mt-4 h-2 overflow-hidden rounded-full bg-slate-100">
            <div
              className="h-full rounded-full bg-slate-950 transition-all"
              style={{
                width: `${today.completion_rate}%`,
              }}
            />
          </div>
        </header>

        <HabitList habits={today.habits} />
      </div>
    </main>
  );
}
