export type TaskStatus =
  | "inbox"
  | "planned"
  | "today"
  | "in_progress"
  | "completed"
  | "cancelled"
  | "archived";

export type TaskPriority = "low" | "medium" | "high";

export interface TaskGoal {
  uuid: string;
  title: string;
}

export interface Task {
  uuid: string;
  title: string;
  description: string;
  status: TaskStatus;
  priority: TaskPriority;
  due_date: string | null;
  goal: TaskGoal | null;
  completed_at: string | null;
  created_at: string;
  updated_at: string;
}

export interface CreateTaskPayload {
  title: string;
  description: string;
  priority: TaskPriority;
  due_date: string | null;
  status?: TaskStatus;
  goal_uuid?: string | null;
}

export interface UpdateTaskPayload {
  title?: string;
  description?: string;
  priority?: TaskPriority;
  due_date?: string | null;
  status?: TaskStatus;
  goal_uuid?: string | null;
}

export interface PaginatedTasks {
  count: number;
  next: string | null;
  previous: string | null;
  results: Task[];
}

export interface TaskTodayResponse {
  overdue: Task[];
  focus: Task | null;
  tasks: Task[];
  completed: Task[];
}

export interface TaskUpcomingDay {
  date: string;
  tasks: Task[];
}

export interface TaskUpcomingResponse {
  days: TaskUpcomingDay[];
}
