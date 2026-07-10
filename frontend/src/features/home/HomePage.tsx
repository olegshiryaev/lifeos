import { useEffect, useState } from "react";

import { Toast } from "@/components/Toast";

import { FocusWidget } from "./components/FocusWidget";
import { GoalsWidget } from "./components/GoalsWidget";
import { GreetingHeader } from "./components/GreetingHeader";
import { HomeSkeleton } from "./components/HomeSkeleton";
import { QuickActionsPanel } from "./components/QuickActionsPanel";
import { TimelineWidget } from "./components/TimelineWidget";
import { TodayWidget } from "./components/TodayWidget";
import { useHomeDashboard } from "./useHomeDashboard";

export function HomePage() {
  const [isQuickActionsOpen, setIsQuickActionsOpen] = useState(false);
  const [successMessage, setSuccessMessage] = useState<string | null>(null);
  const dashboardQuery = useHomeDashboard();

  useEffect(() => {
    if (!successMessage) {
      return;
    }

    const timeoutId = window.setTimeout(() => {
      setSuccessMessage(null);
    }, 3500);

    return () => window.clearTimeout(timeoutId);
  }, [successMessage]);

  if (dashboardQuery.isPending) {
    return (
      <main className="px-4 py-8 sm:px-6 lg:px-8">
        <div className="mx-auto max-w-7xl">
          <HomeSkeleton />
        </div>
      </main>
    );
  }

  if (dashboardQuery.isError) {
    return (
      <main className="grid min-h-[calc(100vh-4rem)] place-items-center px-4">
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

  return (
    <>
      <main className="px-4 py-8 sm:px-6 lg:px-8">
        <div className="mx-auto max-w-7xl">
          <GreetingHeader
            greeting={dashboard.greeting}
            onQuickAdd={() => setIsQuickActionsOpen(true)}
          />

          <div className="grid gap-5 lg:grid-cols-12">
            <FocusWidget focus={dashboard.focus} />
            <TodayWidget today={dashboard.today} />
            <GoalsWidget goals={dashboard.goals} />
            <TimelineWidget timeline={dashboard.timeline} />
          </div>
        </div>
      </main>

      <QuickActionsPanel
        actions={dashboard.quick_actions}
        isOpen={isQuickActionsOpen}
        onClose={() => setIsQuickActionsOpen(false)}
        onGoalCreated={() =>
          setSuccessMessage("Цель создана и добавлена в Timeline.")
        }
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
