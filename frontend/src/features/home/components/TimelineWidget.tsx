import { Clock3 } from "lucide-react";

import { formatTimelineTime } from "@/lib/date";

import type { TimelineItem } from "../types";
import { DashboardCard } from "./DashboardCard";

interface TimelineWidgetProps {
  timeline: TimelineItem[];
}

export function TimelineWidget({
  timeline,
}: TimelineWidgetProps) {
  return (
    <DashboardCard
      className="lg:col-span-7"
      icon={<Clock3 className="text-violet-500" size={18} />}
      title="Последние события"
    >
      {timeline.length ? (
        <div className="space-y-4">
          {timeline.slice(0, 5).map((item) => (
            <article
              className="flex gap-3 border-b border-slate-100 pb-4 last:border-0 last:pb-0"
              key={`${item.event_type}-${item.occurred_at}`}
            >
              <div className="mt-1 h-2.5 w-2.5 shrink-0 rounded-full bg-slate-300" />

              <div className="min-w-0 flex-1">
                <div className="flex items-start justify-between gap-4">
                  <p className="font-medium text-slate-800">
                    {item.title}
                  </p>

                  <time
                    className="shrink-0 text-xs text-slate-400"
                    dateTime={item.occurred_at}
                  >
                    {formatTimelineTime(item.occurred_at)}
                  </time>
                </div>

                {item.description && (
                  <p className="mt-1 truncate text-sm text-slate-500">
                    {item.description}
                  </p>
                )}
              </div>
            </article>
          ))}
        </div>
      ) : (
        <p className="text-sm text-slate-500">
          Событий пока нет. LifeOS начнёт собирать историю по мере работы.
        </p>
      )}
    </DashboardCard>
  );
}
