export type GoalCategory =
  | "health"
  | "finance"
  | "work"
  | "education"
  | "relationships"
  | "home"
  | "other";

export interface CreateGoalPayload {
  title: string;
  description: string;
  category: GoalCategory;
  deadline: string | null;
}

export interface Goal {
  uuid: string;
  title: string;
  description: string;
  category: GoalCategory;
  status: string;
  deadline: string | null;
  completed_at: string | null;
  created_at: string;
  updated_at: string;
}

export interface PaginatedGoals {
  count: number;
  next: string | null;
  previous: string | null;
  results: Goal[];
}
