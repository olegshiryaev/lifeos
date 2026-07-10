import { useState, type PropsWithChildren } from "react";
import {
  CalendarDays,
  Goal,
  Home,
  LogOut,
  Menu,
  Sparkles,
  History,
  X,
} from "lucide-react";

import type { SessionUser } from "@/features/auth/types";
import { useLogout } from "@/features/auth/useSession";

interface AppShellProps extends PropsWithChildren {
  user: SessionUser;
}

interface NavigationItem {
  label: string;
  icon: typeof Home;
  isActive?: boolean;
  isDisabled?: boolean;
}

const navigationItems: NavigationItem[] = [
  {
    label: "Главная",
    icon: Home,
    isActive: true,
  },
  {
    label: "Цели",
    icon: Goal,
    isDisabled: true,
  },
  {
    label: "Timeline",
    icon: History,
    isDisabled: true,
  },
  {
    label: "Календарь",
    icon: CalendarDays,
    isDisabled: true,
  },
];

export function AppShell({ user, children }: AppShellProps) {
  const [isMobileMenuOpen, setIsMobileMenuOpen] = useState(false);
  const logoutMutation = useLogout();

  function handleLogout() {
    logoutMutation.mutate();
  }

  return (
    <div className="min-h-screen bg-slate-50">
      <aside className="fixed inset-y-0 left-0 z-40 hidden w-72 border-r border-slate-200 bg-white lg:flex lg:flex-col">
        <SidebarContent
          isLoggingOut={logoutMutation.isPending}
          onLogout={handleLogout}
          user={user}
        />
      </aside>

      {isMobileMenuOpen && (
        <div className="fixed inset-0 z-50 lg:hidden">
          <button
            aria-label="Закрыть меню"
            className="absolute inset-0 bg-slate-950/40 backdrop-blur-sm"
            onClick={() => setIsMobileMenuOpen(false)}
            type="button"
          />

          <aside className="relative h-full w-[min(85vw,320px)] bg-white shadow-2xl">
            <button
              aria-label="Закрыть меню"
              className="absolute right-4 top-4 rounded-xl p-2 text-slate-500 transition hover:bg-slate-100 hover:text-slate-950"
              onClick={() => setIsMobileMenuOpen(false)}
              type="button"
            >
              <X size={20} />
            </button>

            <SidebarContent
              isLoggingOut={logoutMutation.isPending}
              onLogout={handleLogout}
              user={user}
            />
          </aside>
        </div>
      )}

      <div className="lg:pl-72">
        <header className="sticky top-0 z-30 flex h-16 items-center justify-between border-b border-slate-200/80 bg-white/90 px-4 backdrop-blur sm:px-6 lg:px-8">
          <button
            aria-label="Открыть меню"
            className="rounded-xl p-2 text-slate-600 transition hover:bg-slate-100 hover:text-slate-950 lg:hidden"
            onClick={() => setIsMobileMenuOpen(true)}
            type="button"
          >
            <Menu size={22} />
          </button>

          <div className="hidden lg:block">
            <p className="text-sm font-medium text-slate-500">
              Personal Operating System
            </p>
          </div>

          <div className="flex items-center gap-3">
            <div className="hidden text-right sm:block">
              <p className="text-sm font-semibold text-slate-900">
                {user.display_name}
              </p>
              <p className="text-xs text-slate-500">{user.email}</p>
            </div>

            <div
              aria-hidden="true"
              className="grid h-10 w-10 place-items-center rounded-2xl bg-slate-950 text-sm font-semibold text-white"
            >
              {getInitials(user.display_name)}
            </div>
          </div>
        </header>

        <div>{children}</div>
      </div>
    </div>
  );
}

interface SidebarContentProps {
  user: SessionUser;
  isLoggingOut: boolean;
  onLogout: () => void;
}

function SidebarContent({
  user,
  isLoggingOut,
  onLogout,
}: SidebarContentProps) {
  return (
    <div className="flex h-full flex-col px-5 py-6">
      <div className="flex items-center gap-3 px-2">
        <div className="grid h-11 w-11 place-items-center rounded-2xl bg-slate-950 text-white">
          <Sparkles size={20} />
        </div>

        <div>
          <p className="text-base font-semibold text-slate-950">LifeOS</p>
          <p className="text-xs text-slate-500">Version 0.1</p>
        </div>
      </div>

      <nav className="mt-10 space-y-1.5">
        {navigationItems.map((item) => {
          const Icon = item.icon;

          return (
            <button
              className={[
                "flex w-full items-center gap-3 rounded-2xl px-3.5 py-3 text-left text-sm font-medium transition",
                item.isActive
                  ? "bg-slate-950 text-white shadow-sm"
                  : "text-slate-600 hover:bg-slate-100 hover:text-slate-950",
                item.isDisabled
                  ? "cursor-not-allowed opacity-45 hover:bg-transparent hover:text-slate-600"
                  : "",
              ].join(" ")}
              disabled={item.isDisabled}
              key={item.label}
              type="button"
            >
              <Icon size={18} />
              <span className="flex-1">{item.label}</span>

              {item.isDisabled && (
                <span className="text-[10px] font-semibold uppercase tracking-wide">
                  Скоро
                </span>
              )}
            </button>
          );
        })}
      </nav>

      <div className="mt-auto">
        <div className="mb-3 rounded-2xl bg-slate-50 p-3 lg:hidden">
          <p className="truncate text-sm font-semibold text-slate-900">
            {user.display_name}
          </p>
          <p className="mt-0.5 truncate text-xs text-slate-500">
            {user.email}
          </p>
        </div>

        <button
          className="flex w-full items-center gap-3 rounded-2xl px-3.5 py-3 text-left text-sm font-medium text-slate-600 transition hover:bg-red-50 hover:text-red-700 disabled:cursor-not-allowed disabled:opacity-60"
          disabled={isLoggingOut}
          onClick={onLogout}
          type="button"
        >
          <LogOut size={18} />
          {isLoggingOut ? "Выходим…" : "Выйти"}
        </button>
      </div>
    </div>
  );
}

function getInitials(displayName: string): string {
  const parts = displayName
    .trim()
    .split(/\s+/)
    .filter(Boolean)
    .slice(0, 2);

  if (!parts.length) {
    return "U";
  }

  return parts.map((part) => part[0].toUpperCase()).join("");
}
