interface TasksLoadingProps {
  rows?: number;
}

export function TasksLoading({
  rows = 4,
}: TasksLoadingProps) {
  return (
    <div className="space-y-3">
      {Array.from({ length: rows }).map((_, index) => (
        <div
          className="h-24 animate-pulse rounded-3xl bg-slate-200"
          key={index}
        />
      ))}
    </div>
  );
}

interface TasksErrorProps {
  onRetry: () => void;
}

export function TasksError({
  onRetry,
}: TasksErrorProps) {
  return (
    <section className="rounded-3xl border border-red-100 bg-white p-8 text-center shadow-card">
      <p className="font-semibold text-slate-900">
        Не удалось загрузить задачи
      </p>
      <p className="mt-2 text-sm text-slate-500">
        Проверь доступность API и повтори запрос.
      </p>
      <button
        className="mt-5 rounded-2xl bg-slate-950 px-4 py-2.5 text-sm font-semibold text-white"
        onClick={onRetry}
        type="button"
      >
        Повторить
      </button>
    </section>
  );
}
