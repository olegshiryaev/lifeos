import {
  useMutation,
  useQuery,
  useQueryClient,
} from "@tanstack/react-query";

import { getSession, login, logout } from "./api";

export const sessionQueryKey = ["auth", "session"] as const;

export function useSession() {
  return useQuery({
    queryKey: sessionQueryKey,
    queryFn: getSession,
    staleTime: 60_000,
    retry: false,
  });
}

export function useLogin() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: login,
    onSuccess: (session) => {
      queryClient.setQueryData(sessionQueryKey, session);
      void queryClient.invalidateQueries({
        queryKey: ["home", "dashboard"],
      });
    },
  });
}

export function useLogout() {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: logout,
    onSuccess: () => {
      queryClient.setQueryData(sessionQueryKey, {
        authenticated: false,
        user: null,
      });
      queryClient.removeQueries({
        queryKey: ["home", "dashboard"],
      });
    },
  });
}
