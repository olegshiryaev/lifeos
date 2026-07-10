import { useEffect, useState } from "react";

import { Toast } from "@/components/Toast";

import { CreateTaskPanel } from "../components/CreateTaskPanel";
import { TaskDetailsPanel } from "../components/TaskDetailsPanel";
import { TaskList } from "../components/TaskList";
import { TasksPageHeader } from "../components/TasksPageHeader";
import {
  TasksError,
  TasksLoading,
} from "../components/TasksState";
import { useTodayTasks } from "../hooks";
import type { Task } from "../types";

export function TodayTasksPage() {
  const [isCreateOpen, setIsCreateOpen] = useState(false);
  const [selectedTask, setSelectedTask] = useState<Task | null>(
    null,
  );
  const [successMessage, setSuccessMessage] = useState<
    string | null
  >(null);

  const tasksQuery = useTodayTasks();

  useEffect(() => {
    if (!successMessage) {
      return;
    }

    const timeoutId = window.setTimeout(() => {
      setSuccessMessage(null);
    }, 3000);

    return () => window.clearTimeout(timeoutId);
  }, [successMessage]);

  function showSuccess(message: string) {
    setSuccessMessage(message);
  }

  return (
    <>
      <main className="px-4 py-8 sm:px-6 lg:px-8">
        <div className="mx-auto max-w-5xl">
          <TasksPageHeader
            description="Только то, что действительно требует внимания сегодня."
            eyebrow="Tasks"
            onCreate={() => setIsCreateOpen(true)}
            title="Сегодня"
          />

          {tasksQuery.isPending && <TasksLoading />}

          {tasksQuery.isError && (
            <TasksError onRetry={() => tasksQuery.refetch()} />
          )}

          {tasksQuery.data && (
            <div className="space-y-8">
              <section>
                <h2 className="mb-3 text-sm font-semibold uppercase tracking-wide text-slate-500">
                  Требуют решения
                </h2>

                <TaskList
                  emptyDescription="Нет задач, которые требуют переноса или отмены."
                  emptyTitle="Просроченных задач нет"
                  onCompleted={() =>
                    showSuccess("Задача завершена.")
                  }
                  onTaskOpen={setSelectedTask}
                  showMoveToToday
                  tasks={tasksQuery.data.overdue}
                />
              </section>

              <section>
                <h2 className="mb-3 text-sm font-semibold uppercase tracking-wide text-slate-500">
                  На сегодня
                </h2>

                <TaskList
                  emptyDescription="Добавь задачу или перенеси её из Inbox."
                  emptyTitle="На сегодня ничего не запланировано"
                  onCompleted={() =>
                    showSuccess("Задача завершена.")
                  }
                  onTaskOpen={setSelectedTask}
                  showMoveToTomorrow
                  tasks={tasksQuery.data.tasks}
                />
              </section>

              {tasksQuery.data.completed.length > 0 && (
                <section>
                  <h2 className="mb-3 text-sm font-semibold uppercase tracking-wide text-slate-500">
                    Завершено сегодня
                  </h2>

                  <TaskList
                    emptyDescription=""
                    emptyTitle=""
                    onTaskOpen={setSelectedTask}
                    tasks={tasksQuery.data.completed}
                  />
                </section>
              )}
            </div>
          )}
        </div>
      </main>

      <CreateTaskPanel
        initialStatus="today"
        isOpen={isCreateOpen}
        onClose={() => setIsCreateOpen(false)}
        onCreated={() => {
          setIsCreateOpen(false);
          showSuccess("Задача создана.");
        }}
      />

      <TaskDetailsPanel
        isOpen={Boolean(selectedTask)}
        onCancelled={() => showSuccess("Задача отменена.")}
        onClose={() => setSelectedTask(null)}
        onDeleted={() => showSuccess("Задача удалена.")}
        onSaved={() => showSuccess("Задача обновлена.")}
        task={selectedTask}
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
