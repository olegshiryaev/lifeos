import { useCreateHabit } from "../hooks";
import { HabitForm } from "./HabitForm";

interface CreateHabitFormProps {
  onCancel: () => void;
  onSuccess: () => void;
}

export function CreateHabitForm({
  onCancel,
  onSuccess,
}: CreateHabitFormProps) {
  const createMutation = useCreateHabit();

  return (
    <HabitForm
      error={createMutation.error}
      isPending={createMutation.isPending}
      onCancel={onCancel}
      onSubmit={async (values) => {
        await createMutation.mutateAsync(values);
        onSuccess();
      }}
      pendingLabel="Создаём…"
      submitLabel="Создать привычку"
    />
  );
}
