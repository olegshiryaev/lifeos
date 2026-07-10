export function HomeSkeleton() {
  return (
    <div className="grid animate-pulse gap-5 lg:grid-cols-12">
      <div className="h-40 rounded-3xl bg-slate-200 lg:col-span-8" />
      <div className="h-40 rounded-3xl bg-slate-200 lg:col-span-4" />
      <div className="h-48 rounded-3xl bg-slate-200 lg:col-span-5" />
      <div className="h-48 rounded-3xl bg-slate-200 lg:col-span-7" />
    </div>
  );
}
