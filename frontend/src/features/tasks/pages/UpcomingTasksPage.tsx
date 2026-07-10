import { useState } from "react";

import { formatTaskGroupDate } from "@/lib/date";

import { TaskDetailsPanel } from "../components/TaskDetailsPanel";
import { TaskList } from "../components/TaskList";
import { TasksPageHeader } from "../components/TasksPageHeader";
import {
  TasksError,
  TasksLoading,
} from "../components/TasksState";
import { useUpcomingTasks } from "../hooks";
import type { Task } from "../types";

export function UpcomingTasksPage() {
  const [selectedTask, setSelectedTask] = useState<Task | null>(null);
  const tasksQuery = useUpcomingTasks(14);

  return (
    <>
      <main className="px-4 py-8 sm:px-6 lg:px-8">
        <div className="mx-auto max-w-5xl">
          <TasksPageHeader
            description="Задачи, запланированные на ближайшие 14 дней."
            eyebrow="Tasks"
            title="Upcoming"
          />

          {tasksQuery.isPending && <TasksLoading />}

          {tasksQuery.isError && (
            <TasksError onRetry={() => tasksQuery.refetch()} />
          )}

          {tasksQuery.data &&
            (tasksQuery.data.days.length ? (
              <div className="space-y-8">
                {tasksQuery.data.days.map((day) => (
                  <section key={day.date}>
                    <h2 className="mb-3 text-sm font-semibold capitalize text-slate-600">
                      {formatTaskGroupDate(day.date)}
                    </h2>

                    <TaskList
                      emptyDescription=""
                      emptyTitle=""
                      onTaskOpen={setSelectedTask}
                      tasks={day.tasks}
                    />
                  </section>
                ))}
              </div>
            ) : (
              <TaskList
                emptyDescription="На ближайшие две недели задач нет."
                emptyTitle="Будущие задачи не запланированы"
                tasks={[]}
              />
            ))}
        </div>
      </main>

      <TaskDetailsPanel
        isOpen={Boolean(selectedTask)}
        onClose={() => setSelectedTask(null)}
        task={selectedTask}
      />
    </>
  );
}
