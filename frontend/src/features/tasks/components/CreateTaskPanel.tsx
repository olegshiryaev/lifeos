import { useEffect } from "react";
import { X } from "lucide-react";

import type { TaskStatus } from "../types";
import { CreateTaskForm } from "./CreateTaskForm";

interface CreateTaskPanelProps {
  isOpen: boolean;
  initialStatus?: TaskStatus;
  onClose: () => void;
  onCreated: () => void;
}

export function CreateTaskPanel({
  isOpen,
  initialStatus = "inbox",
  onClose,
  onCreated,
}: CreateTaskPanelProps) {
  useEffect(() => {
    if (!isOpen) {
      return;
    }

    const previousOverflow = document.body.style.overflow;
    document.body.style.overflow = "hidden";

    function handleKeyDown(event: KeyboardEvent) {
      if (event.key === "Escape") {
        onClose();
      }
    }

    window.addEventListener("keydown", handleKeyDown);

    return () => {
      document.body.style.overflow = previousOverflow;
      window.removeEventListener("keydown", handleKeyDown);
    };
  }, [isOpen, onClose]);

  if (!isOpen) {
    return null;
  }

  return (
    <div className="fixed inset-0 z-[60]">
      <button
        aria-label="Закрыть форму"
        className="absolute inset-0 bg-slate-950/40 backdrop-blur-sm"
        onClick={onClose}
        type="button"
      />

      <section
        aria-labelledby="create-task-title"
        aria-modal="true"
        className="absolute inset-x-0 bottom-0 max-h-[92vh] overflow-y-auto rounded-t-[2rem] bg-white p-5 shadow-2xl sm:inset-y-0 sm:left-auto sm:w-[440px] sm:max-h-none sm:rounded-none sm:p-7"
        role="dialog"
      >
        <header className="flex items-start justify-between gap-4">
          <div>
            <p className="text-sm font-medium text-slate-500">
              Tasks
            </p>
            <h2
              className="mt-1 text-2xl font-semibold tracking-tight text-slate-950"
              id="create-task-title"
            >
              Новая задача
            </h2>
          </div>

          <button
            aria-label="Закрыть"
            className="rounded-xl p-2 text-slate-500 hover:bg-slate-100"
            onClick={onClose}
            type="button"
          >
            <X size={20} />
          </button>
        </header>

        <CreateTaskForm
          initialStatus={initialStatus}
          onCancel={onClose}
          onSuccess={onCreated}
        />
      </section>
    </div>
  );
}
