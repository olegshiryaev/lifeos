import { useState } from "react";
import { LoaderCircle } from "lucide-react";
import { ApiError } from "@/lib/api";
import { useCreateHabit } from "../hooks";
import type { HabitScheduleType, HabitType } from "../types";

interface CreateHabitFormProps { onCancel: () => void; onSuccess: () => void; }
const weekdayOptions = [{ value: 1, label: "Пн" }, { value: 2, label: "Вт" }, { value: 3, label: "Ср" }, { value: 4, label: "Чт" }, { value: 5, label: "Пт" }, { value: 6, label: "Сб" }, { value: 7, label: "Вс" }];

function getErrorMessage(error: unknown): string {
  if (!(error instanceof ApiError) || !error.payload || typeof error.payload !== "object") return "Не удалось создать привычку.";
  const messages = Object.values(error.payload).flatMap((value) => Array.isArray(value) ? value.filter((item): item is string => typeof item === "string") : typeof value === "string" ? [value] : value && typeof value === "object" ? Object.values(value).flatMap((nested) => Array.isArray(nested) ? nested.filter((item): item is string => typeof item === "string") : typeof nested === "string" ? [nested] : []) : []);
  return messages[0] ?? "Не удалось создать привычку.";
}

export function CreateHabitForm({ onCancel, onSuccess }: CreateHabitFormProps) {
  const createMutation = useCreateHabit();
  const [title, setTitle] = useState("");
  const [description, setDescription] = useState("");
  const [habitType, setHabitType] = useState<HabitType>("boolean");
  const [scheduleType, setScheduleType] = useState<HabitScheduleType>("every_day");
  const [customDays, setCustomDays] = useState<number[]>([]);
  const [targetValue, setTargetValue] = useState("");
  const [unit, setUnit] = useState("");
  const needsTarget = habitType !== "boolean";

  function toggleDay(day: number) {
    setCustomDays((days) => days.includes(day) ? days.filter((item) => item !== day) : [...days, day].sort());
  }

  async function handleSubmit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();
    try {
      await createMutation.mutateAsync({ title: title.trim(), description: description.trim(), habit_type: habitType, schedule_type: scheduleType, custom_days: scheduleType === "custom" ? customDays : [], target_value: needsTarget && targetValue ? targetValue : null, unit: needsTarget ? unit.trim() : "" });
      onSuccess();
    } catch { /* mutation state renders error */ }
  }

  return <form className="mt-8 space-y-5" onSubmit={handleSubmit}>
    <label className="block"><span className="mb-2 block text-sm font-medium text-slate-700">Название</span><input autoFocus className="w-full rounded-2xl border border-slate-200 px-4 py-3 text-sm outline-none focus:border-slate-400" maxLength={255} onChange={(e) => setTitle(e.target.value)} placeholder="Например, выпить витамин D" required value={title} /></label>
    <label className="block"><span className="mb-2 block text-sm font-medium text-slate-700">Описание</span><textarea className="min-h-24 w-full resize-y rounded-2xl border border-slate-200 px-4 py-3 text-sm outline-none focus:border-slate-400" onChange={(e) => setDescription(e.target.value)} value={description} /></label>
    <label className="block"><span className="mb-2 block text-sm font-medium text-slate-700">Тип</span><select className="w-full rounded-2xl border border-slate-200 bg-white px-4 py-3 text-sm" onChange={(e) => setHabitType(e.target.value as HabitType)} value={habitType}><option value="boolean">Да / нет</option><option value="counter">Счётчик</option><option value="number">Числовое значение</option><option value="duration">Длительность</option><option value="rating">Оценка</option></select></label>
    {needsTarget && <div className="grid gap-4 sm:grid-cols-2"><label><span className="mb-2 block text-sm font-medium text-slate-700">Цель</span><input className="w-full rounded-2xl border border-slate-200 px-4 py-3 text-sm" min="0" onChange={(e) => setTargetValue(e.target.value)} required step="0.01" type="number" value={targetValue} /></label><label><span className="mb-2 block text-sm font-medium text-slate-700">Единица</span><input className="w-full rounded-2xl border border-slate-200 px-4 py-3 text-sm" maxLength={32} onChange={(e) => setUnit(e.target.value)} placeholder="мин, кг, стаканов" value={unit} /></label></div>}
    <label className="block"><span className="mb-2 block text-sm font-medium text-slate-700">Расписание</span><select className="w-full rounded-2xl border border-slate-200 bg-white px-4 py-3 text-sm" onChange={(e) => setScheduleType(e.target.value as HabitScheduleType)} value={scheduleType}><option value="every_day">Каждый день</option><option value="weekdays">По будням</option><option value="custom">По выбранным дням</option></select></label>
    {scheduleType === "custom" && <fieldset><legend className="mb-2 text-sm font-medium text-slate-700">Дни недели</legend><div className="grid grid-cols-7 gap-2">{weekdayOptions.map((day) => <button className={["rounded-xl border px-2 py-2 text-xs font-semibold", customDays.includes(day.value) ? "border-slate-950 bg-slate-950 text-white" : "border-slate-200 bg-white text-slate-600"].join(" ")} key={day.value} onClick={() => toggleDay(day.value)} type="button">{day.label}</button>)}</div></fieldset>}
    {createMutation.isError && <div className="rounded-2xl bg-red-50 px-4 py-3 text-sm text-red-700" role="alert">{getErrorMessage(createMutation.error)}</div>}
    <div className="flex flex-col-reverse gap-3 pt-2 sm:flex-row sm:justify-end"><button className="rounded-2xl border border-slate-200 px-4 py-3 text-sm font-semibold text-slate-700" disabled={createMutation.isPending} onClick={onCancel} type="button">Отмена</button><button className="inline-flex items-center justify-center gap-2 rounded-2xl bg-slate-950 px-4 py-3 text-sm font-semibold text-white disabled:opacity-60" disabled={createMutation.isPending || !title.trim() || (scheduleType === "custom" && customDays.length === 0) || (needsTarget && !targetValue)} type="submit">{createMutation.isPending && <LoaderCircle className="animate-spin" size={18} />}{createMutation.isPending ? "Создаём…" : "Создать привычку"}</button></div>
  </form>;
}
