import { CheckCircle2, X } from "lucide-react";

interface ToastProps {
  message: string;
  onClose: () => void;
}

export function Toast({ message, onClose }: ToastProps) {
  return (
    <div
      aria-live="polite"
      className="fixed bottom-5 right-5 z-[80] flex max-w-sm items-start gap-3 rounded-2xl border border-emerald-100 bg-white p-4 shadow-2xl"
      role="status"
    >
      <CheckCircle2
        className="mt-0.5 shrink-0 text-emerald-500"
        size={20}
      />

      <p className="min-w-0 flex-1 text-sm font-medium text-slate-800">
        {message}
      </p>

      <button
        aria-label="Закрыть уведомление"
        className="rounded-lg p-1 text-slate-400 transition hover:bg-slate-100 hover:text-slate-700"
        onClick={onClose}
        type="button"
      >
        <X size={16} />
      </button>
    </div>
  );
}
