import { apiPost } from "@/lib/api";

import type { CreateGoalPayload, Goal } from "./types";

export function createGoal(
  payload: CreateGoalPayload,
): Promise<Goal> {
  return apiPost<Goal>("/goals/", payload);
}
