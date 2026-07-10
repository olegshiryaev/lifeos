import { Sparkles } from "lucide-react";

import type { FocusCard } from "../types";
import { DashboardCard } from "./DashboardCard";

interface FocusWidgetProps {
  focus: FocusCard;
}

export function FocusWidget({ focus }: FocusWidgetProps) {
  return (
    <DashboardCard
      className="lg:col-span-8"
      icon={<Sparkles className="text-amber-500" size={18} />}
      title="Фокус дня"
    >
      {focus.title ? (
        <>
          <p className="text-2xl font-semibold text-slate-950">
            {focus.title}
          </p>

          {focus.subtitle && (
            <p className="mt-2 text-sm text-slate-500">
              {focus.subtitle}
            </p>
          )}
        </>
      ) : (
        <div className="rounded-2xl border border-dashed border-slate-300 bg-slate-50 p-6">
          <p className="font-medium text-slate-700">
            Главный фокус пока не выбран
          </p>

          <p className="mt-1 text-sm text-slate-500">
            Позже здесь появится самое важное дело дня.
          </p>
        </div>
      )}
    </DashboardCard>
  );
}
