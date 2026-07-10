import { useMutation, useQueryClient } from "@tanstack/react-query";

import { createGoal } from "./api";

export function useCreateGoal() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: createGoal,
    onSuccess: async () => {
      await queryClient.invalidateQueries({
        queryKey: ["home", "dashboard"],
      });
    },
  });
}
