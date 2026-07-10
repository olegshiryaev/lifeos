import {
  ArrowLeft,
  Goal,
  ListTodo,
  NotebookPen,
  X,
  type LucideIcon,
} from "lucide-react";
import { useEffect, useState } from "react";

import { CreateGoalForm } from "@/features/goals/components/CreateGoalForm";

import type { QuickAction } from "../types";

interface QuickActionsPanelProps {
  actions: QuickAction[];
  isOpen: boolean;
  onClose: () => void;
  onGoalCreated: () => void;
}

interface ActionAppearance {
  icon: LucideIcon;
  description: string;
  isAvailable: boolean;
}

type ActiveView = "menu" | "goal";

const actionAppearance: Record<string, ActionAppearance> = {
  task: {
    icon: ListTodo,
    description: "Зафиксировать дело на сегодня или позже.",
    isAvailable: false,
  },
  goal: {
    icon: Goal,
    description: "Добавить новое направление движения.",
    isAvailable: true,
  },
  note: {
    icon: NotebookPen,
    description: "Сохранить мысль, идею или наблюдение.",
    isAvailable: false,
  },
};

export function QuickActionsPanel({
  actions,
  isOpen,
  onClose,
  onGoalCreated,
}: QuickActionsPanelProps) {
  const [activeView, setActiveView] = useState<ActiveView>("menu");

  useEffect(() => {
    if (!isOpen) {
      return;
    }

    const previousOverflow = document.body.style.overflow;
    document.body.style.overflow = "hidden";

    function handleKeyDown(event: KeyboardEvent) {
      if (event.key === "Escape") {
        setActiveView("menu");
        onClose();
      }
    }

    window.addEventListener("keydown", handleKeyDown);

    return () => {
      document.body.style.overflow = previousOverflow;
      window.removeEventListener("keydown", handleKeyDown);
    };
  }, [isOpen, onClose]);

  if (!isOpen) {
    return null;
  }

  function closePanel() {
    setActiveView("menu");
    onClose();
  }

  function handleAction(type: string) {
    if (type === "goal") {
      setActiveView("goal");
    }
  }

  function handleGoalCreated() {
    setActiveView("menu");
    onGoalCreated();
    onClose();
  }

  return (
    <div className="fixed inset-0 z-[60]">
      <button
        aria-label="Закрыть быстрые действия"
        className="absolute inset-0 bg-slate-950/40 backdrop-blur-sm"
        onClick={closePanel}
        type="button"
      />

      <section
        aria-labelledby="quick-actions-title"
        aria-modal="true"
        className="absolute inset-x-0 bottom-0 max-h-[92vh] overflow-y-auto rounded-t-[2rem] bg-white p-5 shadow-2xl sm:inset-y-0 sm:left-auto sm:w-[440px] sm:max-h-none sm:rounded-none sm:p-7"
        role="dialog"
      >
        <header className="flex items-start justify-between gap-4">
          <div className="flex min-w-0 items-start gap-3">
            {activeView !== "menu" && (
              <button
                aria-label="Назад"
                className="mt-0.5 rounded-xl p-2 text-slate-500 transition hover:bg-slate-100 hover:text-slate-950"
                onClick={() => setActiveView("menu")}
                type="button"
              >
                <ArrowLeft size={20} />
              </button>
            )}

            <div>
              <p className="text-sm font-medium text-slate-500">
                Quick Add
              </p>

              <h2
                className="mt-1 text-2xl font-semibold tracking-tight text-slate-950"
                id="quick-actions-title"
              >
                {activeView === "goal"
                  ? "Новая цель"
                  : "Что добавить?"}
              </h2>
            </div>
          </div>

          <button
            aria-label="Закрыть"
            className="rounded-xl p-2 text-slate-500 transition hover:bg-slate-100 hover:text-slate-950"
            onClick={closePanel}
            type="button"
          >
            <X size={20} />
          </button>
        </header>

        {activeView === "goal" ? (
          <CreateGoalForm
            onCancel={() => setActiveView("menu")}
            onSuccess={handleGoalCreated}
          />
        ) : (
          <div className="mt-8 space-y-3">
            {actions.map((action) => {
              const appearance = actionAppearance[action.type];
              const Icon = appearance?.icon ?? NotebookPen;
              const isAvailable = appearance?.isAvailable ?? false;

              return (
                <button
                  className={[
                    "flex w-full items-start gap-4 rounded-2xl border p-4 text-left transition",
                    isAvailable
                      ? "border-slate-200 hover:border-slate-300 hover:bg-slate-50"
                      : "cursor-not-allowed border-slate-100 bg-slate-50/70 opacity-70",
                  ].join(" ")}
                  disabled={!isAvailable}
                  key={action.type}
                  onClick={() => handleAction(action.type)}
                  type="button"
                >
                  <span className="grid h-11 w-11 shrink-0 place-items-center rounded-2xl bg-white text-slate-700 shadow-sm">
                    <Icon size={20} />
                  </span>

                  <span className="min-w-0 flex-1">
                    <span className="flex items-center justify-between gap-3">
                      <span className="font-semibold text-slate-900">
                        {action.label}
                      </span>

                      {!isAvailable && (
                        <span className="text-[10px] font-semibold uppercase tracking-wide text-slate-400">
                          Скоро
                        </span>
                      )}
                    </span>

                    <span className="mt-1 block text-sm leading-6 text-slate-500">
                      {appearance?.description ??
                        "Быстрое действие LifeOS."}
                    </span>
                  </span>
                </button>
              );
            })}
          </div>
        )}
      </section>
    </div>
  );
}
