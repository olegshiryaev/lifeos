import { apiGet, apiPost } from "@/lib/api";

import type {
  LoginPayload,
  SessionResponse,
} from "./types";

export function getSession(): Promise<SessionResponse> {
  return apiGet<SessionResponse>("/auth/session/");
}

export function login(
  payload: LoginPayload,
): Promise<SessionResponse> {
  return apiPost<SessionResponse>("/auth/login/", payload);
}

export function logout(): Promise<void> {
  return apiPost<void>("/auth/logout/");
}
