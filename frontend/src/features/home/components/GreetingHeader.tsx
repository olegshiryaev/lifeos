import { CirclePlus } from "lucide-react";

import { formatHomeDate } from "@/lib/date";

import type { GreetingCard } from "../types";

interface GreetingHeaderProps {
  greeting: GreetingCard;
  onQuickAdd: () => void;
}

export function GreetingHeader({
  greeting,
  onQuickAdd,
}: GreetingHeaderProps) {
  return (
    <header className="mb-8 flex flex-col gap-5 sm:flex-row sm:items-end sm:justify-between">
      <div>
        <p className="mb-2 text-sm font-medium text-slate-500">
          Сегодня
        </p>

        <h1 className="text-3xl font-semibold tracking-tight text-slate-950 sm:text-4xl">
          {greeting.message}
        </h1>

        <p className="mt-2 text-base text-slate-500">
          {greeting.weekday}, {formatHomeDate(greeting.date)}
        </p>
      </div>

      <button
        aria-haspopup="dialog"
        className="inline-flex items-center justify-center gap-2 rounded-2xl bg-slate-950 px-4 py-3 text-sm font-semibold text-white shadow-sm transition hover:bg-slate-800"
        onClick={onQuickAdd}
        type="button"
      >
        <CirclePlus size={18} />
        Быстро добавить
      </button>
    </header>
  );
}
