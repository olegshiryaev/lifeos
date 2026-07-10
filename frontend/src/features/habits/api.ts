import {
  apiGet,
  apiPatch,
  apiPost,
} from "@/lib/api";

import type {
  CreateHabitPayload,
  Habit,
  HabitEntry,
  PaginatedHabits,
  TodayHabits,
  UpdateHabitPayload,
} from "./types";

export function getHabits(): Promise<PaginatedHabits> {
  return apiGet<PaginatedHabits>("/habits/");
}

export function getTodayHabits(): Promise<TodayHabits> {
  return apiGet<TodayHabits>("/habits/today/");
}

export function createHabit(
  payload: CreateHabitPayload,
): Promise<Habit> {
  return apiPost<Habit>("/habits/", payload);
}

export function updateHabit(
  habitUuid: string,
  payload: UpdateHabitPayload,
): Promise<Habit> {
  return apiPatch<Habit>(
    `/habits/${habitUuid}/`,
    payload,
  );
}

export function completeHabit(
  habitUuid: string,
): Promise<HabitEntry> {
  return apiPost<HabitEntry>(
    `/habits/${habitUuid}/complete/`,
    {},
  );
}
