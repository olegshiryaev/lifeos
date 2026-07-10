import {
  apiDelete,
  apiGet,
  apiPatch,
  apiPost,
} from "@/lib/api";

import type {
  CreateTaskPayload,
  PaginatedTasks,
  Task,
  TaskTodayResponse,
  TaskUpcomingResponse,
  UpdateTaskPayload,
} from "./types";

export function getInboxTasks(): Promise<PaginatedTasks> {
  return apiGet<PaginatedTasks>("/tasks/?status=inbox");
}

export function getCompletedTasks(): Promise<PaginatedTasks> {
  return apiGet<PaginatedTasks>(
    "/tasks/?status=completed&ordering=-completed_at",
  );
}

export function getTodayTasks(): Promise<TaskTodayResponse> {
  return apiGet<TaskTodayResponse>("/tasks/today/");
}

export function getUpcomingTasks(
  days = 14,
): Promise<TaskUpcomingResponse> {
  return apiGet<TaskUpcomingResponse>(
    `/tasks/upcoming/?days=${days}`,
  );
}

export function getTask(taskUuid: string): Promise<Task> {
  return apiGet<Task>(`/tasks/${taskUuid}/`);
}

export function createTask(
  payload: CreateTaskPayload,
): Promise<Task> {
  return apiPost<Task>("/tasks/", payload);
}

export function updateTask(
  taskUuid: string,
  payload: UpdateTaskPayload,
): Promise<Task> {
  return apiPatch<Task>(
    `/tasks/${taskUuid}/`,
    payload,
  );
}

export function deleteTask(taskUuid: string): Promise<void> {
  return apiDelete<void>(`/tasks/${taskUuid}/`);
}

export function completeTask(taskUuid: string): Promise<Task> {
  return apiPost<Task>(`/tasks/${taskUuid}/complete/`, {});
}

export function reopenTask(
  taskUuid: string,
  status: "inbox" | "planned" | "today" | "in_progress",
): Promise<Task> {
  return apiPost<Task>(
    `/tasks/${taskUuid}/reopen/`,
    { status },
  );
}

export function moveTaskToToday(
  taskUuid: string,
): Promise<Task> {
  return apiPost<Task>(
    `/tasks/${taskUuid}/move-to-today/`,
    {},
  );
}

export function moveTaskToTomorrow(
  taskUuid: string,
): Promise<Task> {
  return apiPost<Task>(
    `/tasks/${taskUuid}/move-to-tomorrow/`,
    {},
  );
}

export function cancelTask(taskUuid: string): Promise<Task> {
  return apiPost<Task>(`/tasks/${taskUuid}/cancel/`, {});
}
