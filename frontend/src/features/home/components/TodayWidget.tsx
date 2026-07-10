import {
  CalendarDays,
  CheckCircle2,
  ListTodo,
  type LucideIcon,
} from "lucide-react";

import type { TodayCard } from "../types";
import { DashboardCard } from "./DashboardCard";

interface TodayWidgetProps {
  today: TodayCard;
}

interface TodayItem {
  label: string;
  value: number;
  icon: LucideIcon;
}

export function TodayWidget({ today }: TodayWidgetProps) {
  const items: TodayItem[] = [
    {
      label: "Задачи",
      value: today.tasks,
      icon: ListTodo,
    },
    {
      label: "События",
      value: today.events,
      icon: CalendarDays,
    },
    {
      label: "Привычки",
      value: today.habits,
      icon: CheckCircle2,
    },
  ];

  return (
    <DashboardCard
      className="lg:col-span-4"
      icon={<CalendarDays className="text-blue-500" size={18} />}
      title="Сегодня"
    >
      <div className="grid grid-cols-3 gap-3">
        {items.map(({ label, value, icon: Icon }) => (
          <div
            className="rounded-2xl bg-slate-50 p-3 text-center"
            key={label}
          >
            <Icon className="mx-auto text-slate-400" size={18} />
            <p className="mt-2 text-2xl font-semibold text-slate-950">
              {value}
            </p>
            <p className="mt-1 text-xs text-slate-500">{label}</p>
          </div>
        ))}
      </div>
    </DashboardCard>
  );
}
