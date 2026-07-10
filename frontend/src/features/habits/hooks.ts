import {
  useMutation,
  useQuery,
  useQueryClient,
} from "@tanstack/react-query";

import {
  completeHabit,
  createHabit,
  getHabits,
  getTodayHabits,
  updateHabit,
} from "./api";
import type { UpdateHabitPayload } from "./types";

async function invalidateHabitQueries(
  queryClient: ReturnType<typeof useQueryClient>,
) {
  await Promise.all([
    queryClient.invalidateQueries({
      queryKey: ["habits"],
    }),
    queryClient.invalidateQueries({
      queryKey: ["habits", "today"],
    }),
    queryClient.invalidateQueries({
      queryKey: ["home", "dashboard"],
    }),
    queryClient.invalidateQueries({
      queryKey: ["timeline"],
    }),
  ]);
}

export function useHabits() {
  return useQuery({
    queryKey: ["habits"],
    queryFn: getHabits,
  });
}

export function useTodayHabits() {
  return useQuery({
    queryKey: ["habits", "today"],
    queryFn: getTodayHabits,
  });
}

export function useCreateHabit() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: createHabit,
    onSuccess: async () => {
      await invalidateHabitQueries(queryClient);
    },
  });
}

export function useUpdateHabit(habitUuid: string) {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: (payload: UpdateHabitPayload) =>
      updateHabit(habitUuid, payload),
    onSuccess: async () => {
      await invalidateHabitQueries(queryClient);
    },
  });
}

export function useCompleteHabit() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: completeHabit,
    onSuccess: async () => {
      await invalidateHabitQueries(queryClient);
    },
  });
}
