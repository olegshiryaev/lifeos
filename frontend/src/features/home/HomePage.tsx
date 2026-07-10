import {
  CalendarDays,
  CheckCircle2,
  CirclePlus,
  Clock3,
  Goal,
  ListTodo,
  Sparkles,
  type LucideIcon,
} from "lucide-react";

import { DashboardCard } from "./components/DashboardCard";
import { HomeSkeleton } from "./components/HomeSkeleton";
import { useHomeDashboard } from "./useHomeDashboard";

interface TodayItem {
  label: string;
  value: number;
  icon: LucideIcon;
}

export function HomePage() {
  const dashboardQuery = useHomeDashboard();

  if (dashboardQuery.isPending) {
    return (
      <main className="min-h-screen bg-slate-50 px-4 py-8 sm:px-6 lg:px-8">
        <div className="mx-auto max-w-7xl">
          <HomeSkeleton />
        </div>
      </main>
    );
  }

  if (dashboardQuery.isError) {
    return (
      <main className="grid min-h-screen place-items-center bg-slate-50 px-4">
        <section className="max-w-md rounded-3xl border border-slate-200 bg-white p-8 text-center shadow-card">
          <h1 className="text-xl font-semibold text-slate-900">
            Не удалось загрузить Home
          </h1>
          <p className="mt-2 text-sm leading-6 text-slate-500">
            Проверь авторизацию и доступность backend API.
          </p>
          <button
            className="mt-5 rounded-2xl bg-slate-900 px-4 py-2.5 text-sm font-medium text-white"
            onClick={() => dashboardQuery.refetch()}
            type="button"
          >
            Повторить
          </button>
        </section>
      </main>
    );
  }

  const dashboard = dashboardQuery.data;

  const todayItems: TodayItem[] = [
    { label: "Задачи", value: dashboard.today.tasks, icon: ListTodo },
    { label: "События", value: dashboard.today.events, icon: CalendarDays },
    { label: "Привычки", value: dashboard.today.habits, icon: CheckCircle2 },
  ];

  return (
    <main className="min-h-screen bg-slate-50 px-4 py-8 sm:px-6 lg:px-8">
      <div className="mx-auto max-w-7xl">
        <header className="mb-8 flex flex-col gap-5 sm:flex-row sm:items-end sm:justify-between">
          <div>
            <p className="mb-2 text-sm font-medium text-slate-500">LifeOS</p>
            <h1 className="text-3xl font-semibold tracking-tight text-slate-950 sm:text-4xl">
              {dashboard.greeting.message}
            </h1>
            <p className="mt-2 text-base text-slate-500">
              {dashboard.greeting.weekday}, {dashboard.greeting.date}
            </p>
          </div>

          <button
            className="inline-flex items-center justify-center gap-2 rounded-2xl bg-slate-950 px-4 py-3 text-sm font-semibold text-white shadow-sm transition hover:bg-slate-800"
            type="button"
          >
            <CirclePlus size={18} />
            Быстро добавить
          </button>
        </header>

        <div className="grid gap-5 lg:grid-cols-12">
          <DashboardCard
            className="lg:col-span-8"
            icon={<Sparkles className="text-amber-500" size={18} />}
            title="Фокус дня"
          >
            {dashboard.focus.title ? (
              <>
                <p className="text-2xl font-semibold text-slate-950">
                  {dashboard.focus.title}
                </p>
                {dashboard.focus.subtitle && (
                  <p className="mt-2 text-sm text-slate-500">
                    {dashboard.focus.subtitle}
                  </p>
                )}
              </>
            ) : (
              <div className="rounded-2xl border border-dashed border-slate-300 bg-slate-50 p-6">
                <p className="font-medium text-slate-700">
                  Главный фокус пока не выбран
                </p>
                <p className="mt-1 text-sm text-slate-500">
                  Позже здесь появится самое важное дело дня.
                </p>
              </div>
            )}
          </DashboardCard>

          <DashboardCard
            className="lg:col-span-4"
            icon={<CalendarDays className="text-blue-500" size={18} />}
            title="Сегодня"
          >
            <div className="grid grid-cols-3 gap-3">
              {todayItems.map(({ label, value, icon: Icon }) => (
                <div
                  className="rounded-2xl bg-slate-50 p-3 text-center"
                  key={label}
                >
                  <Icon className="mx-auto text-slate-400" size={18} />
                  <p className="mt-2 text-2xl font-semibold text-slate-950">
                    {value}
                  </p>
                  <p className="mt-1 text-xs text-slate-500">{label}</p>
                </div>
              ))}
            </div>
          </DashboardCard>

          <DashboardCard
            className="lg:col-span-5"
            icon={<Goal className="text-emerald-500" size={18} />}
            title="Цели"
          >
            <div className="flex items-end justify-between gap-4">
              <div>
                <p className="text-4xl font-semibold tracking-tight text-slate-950">
                  {dashboard.goals.completion_rate}%
                </p>
                <p className="mt-1 text-sm text-slate-500">Общий прогресс</p>
              </div>
              <div className="text-right text-sm text-slate-500">
                <p>{dashboard.goals.active} активных</p>
                <p>{dashboard.goals.completed} завершено</p>
              </div>
            </div>
            <div className="mt-5 h-2 overflow-hidden rounded-full bg-slate-100">
              <div
                className="h-full rounded-full bg-slate-900"
                style={{ width: `${dashboard.goals.completion_rate}%` }}
              />
            </div>
          </DashboardCard>

          <DashboardCard
            className="lg:col-span-7"
            icon={<Clock3 className="text-violet-500" size={18} />}
            title="Последние события"
          >
            {dashboard.timeline.length ? (
              <div className="space-y-4">
                {dashboard.timeline.slice(0, 5).map((item) => (
                  <article
                    className="flex gap-3 border-b border-slate-100 pb-4 last:border-0 last:pb-0"
                    key={`${item.event_type}-${item.occurred_at}`}
                  >
                    <div className="mt-1 h-2.5 w-2.5 shrink-0 rounded-full bg-slate-300" />
                    <div className="min-w-0">
                      <p className="font-medium text-slate-800">{item.title}</p>
                      {item.description && (
                        <p className="mt-1 truncate text-sm text-slate-500">
                          {item.description}
                        </p>
                      )}
                    </div>
                  </article>
                ))}
              </div>
            ) : (
              <p className="text-sm text-slate-500">
                Событий пока нет. LifeOS начнёт собирать историю по мере работы.
              </p>
            )}
          </DashboardCard>
        </div>
      </div>
    </main>
  );
}