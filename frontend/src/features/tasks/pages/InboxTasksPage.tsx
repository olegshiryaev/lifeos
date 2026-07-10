import { useState } from "react";

import { CreateTaskPanel } from "../components/CreateTaskPanel";
import { TaskDetailsPanel } from "../components/TaskDetailsPanel";
import { TaskList } from "../components/TaskList";
import { TasksPageHeader } from "../components/TasksPageHeader";
import {
  TasksError,
  TasksLoading,
} from "../components/TasksState";
import { useInboxTasks } from "../hooks";
import type { Task } from "../types";

export function InboxTasksPage() {
  const [isCreateOpen, setIsCreateOpen] = useState(false);
  const [selectedTask, setSelectedTask] = useState<Task | null>(null);
  const tasksQuery = useInboxTasks();

  return (
    <>
      <main className="px-4 py-8 sm:px-6 lg:px-8">
        <div className="mx-auto max-w-5xl">
          <TasksPageHeader
            description="Новые и ещё не разобранные задачи."
            eyebrow="Tasks"
            onCreate={() => setIsCreateOpen(true)}
            title="Inbox"
          />

          {tasksQuery.isPending && <TasksLoading />}

          {tasksQuery.isError && (
            <TasksError onRetry={() => tasksQuery.refetch()} />
          )}

          {tasksQuery.data && (
            <TaskList
              emptyDescription="Все новые задачи уже разобраны."
              emptyTitle="Inbox пуст"
              onTaskOpen={setSelectedTask}
              showMoveToToday
              tasks={tasksQuery.data.results}
            />
          )}
        </div>
      </main>

      <CreateTaskPanel
        initialStatus="inbox"
        isOpen={isCreateOpen}
        onClose={() => setIsCreateOpen(false)}
        onCreated={() => setIsCreateOpen(false)}
      />

      <TaskDetailsPanel
        isOpen={Boolean(selectedTask)}
        onClose={() => setSelectedTask(null)}
        task={selectedTask}
      />
    </>
  );
}
