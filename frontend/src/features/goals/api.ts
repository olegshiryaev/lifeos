import { apiGet, apiPost } from "@/lib/api";

import type {
  CreateGoalPayload,
  Goal,
  PaginatedGoals,
} from "./types";

export function getActiveGoals(): Promise<PaginatedGoals> {
  return apiGet<PaginatedGoals>(
    "/goals/?status=active&ordering=title",
  );
}

export function createGoal(
  payload: CreateGoalPayload,
): Promise<Goal> {
  return apiPost<Goal>("/goals/", payload);
}
