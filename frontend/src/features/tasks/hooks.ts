import { useQuery } from "@tanstack/react-query";

import {
  getCompletedTasks,
  getInboxTasks,
  getTask,
  getTodayTasks,
  getUpcomingTasks,
} from "./api";

export function useInboxTasks() {
  return useQuery({
    queryKey: ["tasks", "inbox"],
    queryFn: getInboxTasks,
  });
}

export function useCompletedTasks() {
  return useQuery({
    queryKey: ["tasks", "completed"],
    queryFn: getCompletedTasks,
  });
}

export function useTodayTasks() {
  return useQuery({
    queryKey: ["tasks", "today"],
    queryFn: getTodayTasks,
  });
}

export function useUpcomingTasks(days = 14) {
  return useQuery({
    queryKey: ["tasks", "upcoming", days],
    queryFn: () => getUpcomingTasks(days),
  });
}

export function useTask(taskUuid: string | null) {
  return useQuery({
    queryKey: ["tasks", "detail", taskUuid],
    queryFn: () => getTask(taskUuid as string),
    enabled: Boolean(taskUuid),
  });
}
