import {
  CalendarDays,
  Check,
  Circle,
  Goal,
  LoaderCircle,
  MoveRight,
} from "lucide-react";

import { formatTaskDate } from "@/lib/date";

import {
  useCompleteTask,
  useMoveTaskToToday,
  useMoveTaskToTomorrow,
} from "../mutations";
import type { Task } from "../types";

interface TaskListProps {
  tasks: Task[];
  emptyTitle: string;
  emptyDescription: string;
  showMoveToToday?: boolean;
  showMoveToTomorrow?: boolean;
  onTaskOpen?: (task: Task) => void;
  onCompleted?: () => void;
}

const priorityLabels = {
  low: "Низкий",
  medium: "Средний",
  high: "Высокий",
};

export function TaskList({
  tasks,
  emptyTitle,
  emptyDescription,
  showMoveToToday = false,
  showMoveToTomorrow = false,
  onTaskOpen,
  onCompleted,
}: TaskListProps) {
  const completeMutation = useCompleteTask();
  const moveToTodayMutation = useMoveTaskToToday();
  const moveToTomorrowMutation = useMoveTaskToTomorrow();

  if (!tasks.length) {
    return (
      <section className="rounded-3xl border border-dashed border-slate-300 bg-white p-10 text-center">
        <p className="font-semibold text-slate-800">
          {emptyTitle}
        </p>
        <p className="mt-2 text-sm leading-6 text-slate-500">
          {emptyDescription}
        </p>
      </section>
    );
  }

  return (
    <section className="overflow-hidden rounded-3xl border border-slate-200 bg-white shadow-card">
      {tasks.map((task) => {
        const isCompleting =
          completeMutation.isPending &&
          completeMutation.variables === task.uuid;
        const isMovingToday =
          moveToTodayMutation.isPending &&
          moveToTodayMutation.variables === task.uuid;
        const isMovingTomorrow =
          moveToTomorrowMutation.isPending &&
          moveToTomorrowMutation.variables === task.uuid;

        return (
          <article
            className="flex gap-4 border-b border-slate-100 p-4 last:border-0 sm:p-5"
            key={task.uuid}
          >
            <button
              aria-label={`Завершить задачу: ${task.title}`}
              className="mt-0.5 text-slate-300 transition hover:text-emerald-500 disabled:cursor-default"
              disabled={isCompleting || task.status === "completed"}
              onClick={() =>
                completeMutation.mutate(task.uuid, {
                  onSuccess: () => onCompleted?.(),
                })
              }
              type="button"
            >
              {isCompleting ? (
                <LoaderCircle className="animate-spin" size={22} />
              ) : task.status === "completed" ? (
                <Check className="text-emerald-500" size={22} />
              ) : (
                <Circle size={22} />
              )}
            </button>

            <div className="min-w-0 flex-1">
              <button
                className="block w-full text-left"
                onClick={() => onTaskOpen?.(task)}
                type="button"
              >
                <p
                  className={[
                    "font-medium text-slate-900",
                    task.status === "completed"
                      ? "line-through text-slate-400"
                      : "",
                  ].join(" ")}
                >
                  {task.title}
                </p>

                {task.description && (
                  <p className="mt-1 line-clamp-2 text-sm leading-6 text-slate-500">
                    {task.description}
                  </p>
                )}

                <div className="mt-3 flex flex-wrap items-center gap-3 text-xs text-slate-400">
                  <span>
                    Приоритет: {priorityLabels[task.priority]}
                  </span>

                  {task.due_date && (
                    <span className="inline-flex items-center gap-1">
                      <CalendarDays size={14} />
                      {formatTaskDate(task.due_date)}
                    </span>
                  )}

                  {task.goal && (
                    <span className="inline-flex items-center gap-1">
                      <Goal size={14} />
                      {task.goal.title}
                    </span>
                  )}
                </div>
              </button>

              {(showMoveToToday || showMoveToTomorrow) &&
                task.status !== "completed" && (
                  <div className="mt-4 flex flex-wrap gap-2">
                    {showMoveToToday && (
                      <button
                        className="inline-flex items-center gap-2 rounded-xl bg-slate-100 px-3 py-2 text-xs font-semibold text-slate-700 transition hover:bg-slate-200 disabled:opacity-60"
                        disabled={isMovingToday}
                        onClick={() =>
                          moveToTodayMutation.mutate(task.uuid)
                        }
                        type="button"
                      >
                        {isMovingToday ? (
                          <LoaderCircle
                            className="animate-spin"
                            size={14}
                          />
                        ) : (
                          <MoveRight size={14} />
                        )}
                        Сегодня
                      </button>
                    )}

                    {showMoveToTomorrow && (
                      <button
                        className="inline-flex items-center gap-2 rounded-xl bg-slate-100 px-3 py-2 text-xs font-semibold text-slate-700 transition hover:bg-slate-200 disabled:opacity-60"
                        disabled={isMovingTomorrow}
                        onClick={() =>
                          moveToTomorrowMutation.mutate(task.uuid)
                        }
                        type="button"
                      >
                        {isMovingTomorrow ? (
                          <LoaderCircle
                            className="animate-spin"
                            size={14}
                          />
                        ) : (
                          <CalendarDays size={14} />
                        )}
                        Завтра
                      </button>
                    )}
                  </div>
                )}
            </div>
          </article>
        );
      })}
    </section>
  );
}
