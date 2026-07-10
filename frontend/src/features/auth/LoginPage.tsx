import { useState } from "react";
import { LockKeyhole, Mail, Sparkles } from "lucide-react";

import { ApiError } from "@/lib/api";

import { useLogin } from "./useSession";

function getLoginError(error: unknown): string {
  if (!(error instanceof ApiError)) {
    return "Не удалось выполнить вход. Попробуйте ещё раз.";
  }

  if (
    error.payload &&
    typeof error.payload === "object" &&
    "detail" in error.payload
  ) {
    const detail = error.payload.detail;

    if (Array.isArray(detail)) {
      return detail.join(" ");
    }

    if (typeof detail === "string") {
      return detail;
    }
  }

  return "Неверный email или пароль.";
}

export function LoginPage() {
  const loginMutation = useLogin();
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  function handleSubmit(event: React.FormEvent<HTMLFormElement>) {
    event.preventDefault();

    loginMutation.mutate({
      email,
      password,
    });
  }

  return (
    <main className="grid min-h-screen bg-slate-50 lg:grid-cols-2">
      <section className="hidden bg-slate-950 p-12 text-white lg:flex lg:flex-col lg:justify-between">
        <div className="inline-flex items-center gap-2 text-sm font-semibold">
          <Sparkles size={18} />
          LifeOS
        </div>

        <div className="max-w-xl">
          <p className="text-sm font-medium uppercase tracking-[0.24em] text-slate-400">
            Personal Operating System
          </p>
          <h1 className="mt-6 text-5xl font-semibold leading-tight tracking-tight">
            Помни меньше.
            <br />
            Живи больше.
          </h1>
          <p className="mt-6 max-w-lg text-lg leading-8 text-slate-300">
            Спокойно проживай сегодняшний день, не забывая о будущем.
          </p>
        </div>

        <p className="text-sm text-slate-500">
          LifeOS · Version 0.1
        </p>
      </section>

      <section className="flex items-center justify-center px-5 py-10 sm:px-8">
        <div className="w-full max-w-md">
          <div className="mb-8 lg:hidden">
            <p className="text-sm font-semibold text-slate-950">LifeOS</p>
          </div>

          <h2 className="text-3xl font-semibold tracking-tight text-slate-950">
            Вход в LifeOS
          </h2>
          <p className="mt-2 text-sm leading-6 text-slate-500">
            Войди, чтобы открыть свой сегодняшний день.
          </p>

          <form className="mt-8 space-y-5" onSubmit={handleSubmit}>
            <label className="block">
              <span className="mb-2 block text-sm font-medium text-slate-700">
                Email
              </span>
              <div className="flex items-center gap-3 rounded-2xl border border-slate-200 bg-white px-4 shadow-sm focus-within:border-slate-400">
                <Mail className="text-slate-400" size={18} />
                <input
                  autoComplete="email"
                  className="min-w-0 flex-1 border-0 bg-transparent py-3.5 text-sm outline-none"
                  onChange={(event) => setEmail(event.target.value)}
                  placeholder="oleg@example.com"
                  required
                  type="email"
                  value={email}
                />
              </div>
            </label>

            <label className="block">
              <span className="mb-2 block text-sm font-medium text-slate-700">
                Пароль
              </span>
              <div className="flex items-center gap-3 rounded-2xl border border-slate-200 bg-white px-4 shadow-sm focus-within:border-slate-400">
                <LockKeyhole className="text-slate-400" size={18} />
                <input
                  autoComplete="current-password"
                  className="min-w-0 flex-1 border-0 bg-transparent py-3.5 text-sm outline-none"
                  onChange={(event) => setPassword(event.target.value)}
                  required
                  type="password"
                  value={password}
                />
              </div>
            </label>

            {loginMutation.isError && (
              <div className="rounded-2xl bg-red-50 px-4 py-3 text-sm text-red-700">
                {getLoginError(loginMutation.error)}
              </div>
            )}

            <button
              className="flex w-full items-center justify-center rounded-2xl bg-slate-950 px-4 py-3.5 text-sm font-semibold text-white transition hover:bg-slate-800 disabled:cursor-not-allowed disabled:opacity-60"
              disabled={loginMutation.isPending}
              type="submit"
            >
              {loginMutation.isPending ? "Входим…" : "Войти"}
            </button>
          </form>
        </div>
      </section>
    </main>
  );
}
