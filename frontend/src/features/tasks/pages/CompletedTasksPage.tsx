import { useState } from "react";

import { TaskDetailsPanel } from "../components/TaskDetailsPanel";
import { TaskList } from "../components/TaskList";
import { TasksPageHeader } from "../components/TasksPageHeader";
import {
  TasksError,
  TasksLoading,
} from "../components/TasksState";
import { useCompletedTasks } from "../hooks";
import type { Task } from "../types";

export function CompletedTasksPage() {
  const [selectedTask, setSelectedTask] = useState<Task | null>(null);
  const tasksQuery = useCompletedTasks();

  return (
    <>
      <main className="px-4 py-8 sm:px-6 lg:px-8">
        <div className="mx-auto max-w-5xl">
          <TasksPageHeader
            description="История завершённых дел."
            eyebrow="Tasks"
            title="Completed"
          />

          {tasksQuery.isPending && <TasksLoading />}

          {tasksQuery.isError && (
            <TasksError onRetry={() => tasksQuery.refetch()} />
          )}

          {tasksQuery.data && (
            <TaskList
              emptyDescription="Здесь появятся выполненные задачи."
              emptyTitle="Пока ничего не завершено"
              onTaskOpen={setSelectedTask}
              tasks={tasksQuery.data.results}
            />
          )}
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
