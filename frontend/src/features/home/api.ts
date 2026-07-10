import { apiGet } from "@/lib/api";

import type { HomeDashboard } from "./types";

export function getHomeDashboard(): Promise<HomeDashboard> {
  return apiGet<HomeDashboard>("/home/");
}
