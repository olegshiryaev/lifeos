import type { PropsWithChildren, ReactNode } from "react";

interface DashboardCardProps extends PropsWithChildren {
  title: string;
  icon?: ReactNode;
  action?: ReactNode;
  className?: string;
}

export function DashboardCard({
  title,
  icon,
  action,
  className = "",
  children,
}: DashboardCardProps) {
  return (
    <section
      className={[
        "rounded-3xl border border-slate-200/80 bg-white p-5 shadow-card",
        className,
      ].join(" ")}
    >
      <header className="mb-4 flex items-center justify-between gap-4">
        <div className="flex items-center gap-2">
          {icon}
          <h2 className="text-sm font-semibold text-slate-900">{title}</h2>
        </div>
        {action}
      </header>
      {children}
    </section>
  );
}
