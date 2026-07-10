import { CirclePlus } from "lucide-react";

interface TasksPageHeaderProps {
  eyebrow: string;
  title: string;
  description: string;
  onCreate?: () => void;
}

export function TasksPageHeader({
  eyebrow,
  title,
  description,
  onCreate,
}: TasksPageHeaderProps) {
  return (
    <header className="mb-8 flex flex-col gap-5 sm:flex-row sm:items-end sm:justify-between">
      <div>
        <p className="text-sm font-medium text-slate-500">
          {eyebrow}
        </p>

        <h1 className="mt-2 text-3xl font-semibold tracking-tight text-slate-950">
          {title}
        </h1>

        <p className="mt-2 max-w-2xl text-sm leading-6 text-slate-500">
          {description}
        </p>
      </div>

      {onCreate && (
        <button
          className="inline-flex items-center justify-center gap-2 rounded-2xl bg-slate-950 px-4 py-3 text-sm font-semibold text-white"
          onClick={onCreate}
          type="button"
        >
          <CirclePlus size={18} />
          Новая задача
        </button>
      )}
    </header>
  );
}