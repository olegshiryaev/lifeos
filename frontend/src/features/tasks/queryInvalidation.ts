import type { QueryClient } from "@tanstack/react-query";

export async function invalidateTaskQueries(
  queryClient: QueryClient,
): Promise<void> {
  await Promise.all([
    queryClient.invalidateQueries({
      queryKey: ["tasks"],
    }),
    queryClient.invalidateQueries({
      queryKey: ["home", "dashboard"],
    }),
  ]);
}
