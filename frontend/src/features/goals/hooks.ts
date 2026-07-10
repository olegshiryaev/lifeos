import { useQuery } from "@tanstack/react-query";

import { getActiveGoals } from "./api";

export function useActiveGoals() {
  return useQuery({
    queryKey: ["goals", "active"],
    queryFn: getActiveGoals,
  });
}
