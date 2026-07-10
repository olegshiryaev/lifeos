import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";
import { createHabit, getHabits } from "./api";

export function useHabits() {
  return useQuery({ queryKey: ["habits"], queryFn: getHabits });
}

export function useCreateHabit() {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: createHabit,
    onSuccess: async () => {
      await Promise.all([
        queryClient.invalidateQueries({ queryKey: ["habits"] }),
        queryClient.invalidateQueries({ queryKey: ["home", "dashboard"] }),
      ]);
    },
  });
}
