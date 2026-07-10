export type HabitType =
  | "boolean"
  | "counter"
  | "number"
  | "duration"
  | "rating";

export type HabitScheduleType =
  | "every_day"
  | "weekdays"
  | "custom";

export interface Habit {
  uuid: string;
  title: string;
  description: string;
  habit_type: HabitType;
  schedule_type: HabitScheduleType;
  custom_days: number[];
  target_value: string | null;
  unit: string;
  is_active: boolean;
  created_at: string;
  updated_at: string;
}

export interface HabitFormValues {
  title: string;
  description: string;
  habit_type: HabitType;
  schedule_type: HabitScheduleType;
  custom_days: number[];
  target_value: string | null;
  unit: string;
}

export type CreateHabitPayload = HabitFormValues;

export type UpdateHabitPayload = Partial<HabitFormValues>;

export interface PaginatedHabits {
  count: number;
  next: string | null;
  previous: string | null;
  results: Habit[];
}
