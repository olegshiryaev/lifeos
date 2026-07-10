import {
  useMutation,
  useQueryClient,
} from "@tanstack/react-query";

import {
  cancelTask,
  completeTask,
  createTask,
  deleteTask,
  moveTaskToToday,
  moveTaskToTomorrow,
  reopenTask,
  updateTask,
} from "./api";
import { invalidateTaskQueries } from "./queryInvalidation";
import type {
  Task,
  TaskStatus,
  UpdateTaskPayload,
} from "./types";

export function useCreateTask() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: createTask,
    onSuccess: async () => {
      await invalidateTaskQueries(queryClient);
    },
  });
}

export function useCompleteTask() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: completeTask,
    onMutate: async (taskUuid) => {
      await queryClient.cancelQueries({
        queryKey: ["tasks"],
      });

      const snapshots = queryClient.getQueriesData({
        queryKey: ["tasks"],
      });

      queryClient.setQueriesData(
        { queryKey: ["tasks"] },
        (current: unknown) =>
          optimisticallyCompleteTask(current, taskUuid),
      );

      return { snapshots };
    },
    onError: (_error, _taskUuid, context) => {
      context?.snapshots.forEach(([queryKey, data]) => {
        queryClient.setQueryData(queryKey, data);
      });
    },
    onSettled: async () => {
      await invalidateTaskQueries(queryClient);
    },
  });
}

export function useReopenTask() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: ({
      taskUuid,
      status,
    }: {
      taskUuid: string;
      status: Extract<
        TaskStatus,
        "inbox" | "planned" | "today" | "in_progress"
      >;
    }) => reopenTask(taskUuid, status),
    onSuccess: async () => {
      await invalidateTaskQueries(queryClient);
    },
  });
}

export function useMoveTaskToToday() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: moveTaskToToday,
    onSuccess: async () => {
      await invalidateTaskQueries(queryClient);
    },
  });
}

export function useMoveTaskToTomorrow() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: moveTaskToTomorrow,
    onSuccess: async () => {
      await invalidateTaskQueries(queryClient);
    },
  });
}

export function useUpdateTask(taskUuid: string) {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: (payload: UpdateTaskPayload) =>
      updateTask(taskUuid, payload),
    onSuccess: async () => {
      await invalidateTaskQueries(queryClient);
      await queryClient.invalidateQueries({
        queryKey: ["tasks", "detail", taskUuid],
      });
    },
  });
}

export function useCancelTask() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: cancelTask,
    onSuccess: async () => {
      await invalidateTaskQueries(queryClient);
    },
  });
}

export function useDeleteTask() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: deleteTask,
    onSuccess: async () => {
      await invalidateTaskQueries(queryClient);
    },
  });
}

function optimisticallyCompleteTask(
  current: unknown,
  taskUuid: string,
): unknown {
  if (!current || typeof current !== "object") {
    return current;
  }

  if ("results" in current && Array.isArray(current.results)) {
    return {
      ...current,
      results: current.results.filter(
        (task: Task) => task.uuid !== taskUuid,
      ),
    };
  }

  if (
    "tasks" in current &&
    "overdue" in current &&
    "completed" in current &&
    Array.isArray(current.tasks) &&
    Array.isArray(current.overdue) &&
    Array.isArray(current.completed)
  ) {
    const allActive = [
      ...current.tasks,
      ...current.overdue,
    ] as Task[];
    const completedTask = allActive.find(
      (task) => task.uuid === taskUuid,
    );

    return {
      ...current,
      tasks: current.tasks.filter(
        (task: Task) => task.uuid !== taskUuid,
      ),
      overdue: current.overdue.filter(
        (task: Task) => task.uuid !== taskUuid,
      ),
      completed: completedTask
        ? [
            {
              ...completedTask,
              status: "completed",
              completed_at: new Date().toISOString(),
            },
            ...current.completed,
          ]
        : current.completed,
    };
  }

  return current;
}
