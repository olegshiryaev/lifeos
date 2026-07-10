export interface GreetingCard {
  message: string;
  date: string;
  weekday: string;
}

export interface FocusCard {
  title: string | null;
  subtitle: string | null;
}

export interface TodayCard {
  tasks: number;
  events: number;
  habits: number;
}

export interface GoalsCard {
  active: number;
  completed: number;
  completion_rate: number;
}

export interface TimelineItem {
  title: string;
  description: string;
  event_type: string;
  occurred_at: string;
}

export interface QuickAction {
  type: string;
  label: string;
}

export interface HomeDashboard {
  greeting: GreetingCard;
  focus: FocusCard;
  today: TodayCard;
  goals: GoalsCard;
  timeline: TimelineItem[];
  quick_actions: QuickAction[];
}
