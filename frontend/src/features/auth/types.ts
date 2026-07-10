export interface SessionUser {
  uuid: string;
  email: string;
  first_name: string;
  last_name: string;
  display_name: string;
}

export interface SessionResponse {
  authenticated: boolean;
  user: SessionUser | null;
}

export interface LoginPayload {
  email: string;
  password: string;
}
