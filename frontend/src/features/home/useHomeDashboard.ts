import { useQuery } from "@tanstack/react-query";

import { getHomeDashboard } from "./api";

export function useHomeDashboard() {
  return useQuery({
    queryKey: ["home", "dashboard"],
    queryFn: getHomeDashboard,
  });
}
