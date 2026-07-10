import { Goal } from "lucide-react";

import type { GoalsCard } from "../types";
import { DashboardCard } from "./DashboardCard";

interface GoalsWidgetProps {
  goals: GoalsCard;
}

export function GoalsWidget({ goals }: GoalsWidgetProps) {
  return (
    <DashboardCard
      className="lg:col-span-5"
      icon={<Goal className="text-emerald-500" size={18} />}
      title="Цели"
    >
      <div className="flex items-end justify-between gap-4">
        <div>
          <p className="text-4xl font-semibold tracking-tight text-slate-950">
            {goals.completion_rate}%
          </p>
          <p className="mt-1 text-sm text-slate-500">
            Общий прогресс
          </p>
        </div>

        <div className="text-right text-sm text-slate-500">
          <p>{goals.active} активных</p>
          <p>{goals.completed} завершено</p>
        </div>
      </div>

      <div className="mt-5 h-2 overflow-hidden rounded-full bg-slate-100">
        <div
          className="h-full rounded-full bg-slate-900"
          style={{ width: `${goals.completion_rate}%` }}
        />
      </div>
    </DashboardCard>
  );
}
