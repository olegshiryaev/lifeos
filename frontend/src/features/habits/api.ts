import { apiGet, apiPost } from "@/lib/api";
import type { CreateHabitPayload, Habit, PaginatedHabits } from "./types";

export function getHabits(): Promise<PaginatedHabits> {
  return apiGet<PaginatedHabits>("/habits/");
}

export function createHabit(payload: CreateHabitPayload): Promise<Habit> {
  return apiPost<Habit>("/habits/", payload);
}
