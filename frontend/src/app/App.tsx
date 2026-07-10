import { AppShell } from "@/app/layout/AppShell";
import { LoginPage } from "@/features/auth/LoginPage";
import { useSession } from "@/features/auth/useSession";
import { HomePage } from "@/features/home/HomePage";

export function App() {
  const sessionQuery = useSession();

  if (sessionQuery.isPending) {
    return (
      <main className="grid min-h-screen place-items-center bg-slate-50">
        <p className="text-sm font-medium text-slate-500">
          Загружаем LifeOS…
        </p>
      </main>
    );
  }

  if (
    sessionQuery.isError ||
    !sessionQuery.data.authenticated ||
    !sessionQuery.data.user
  ) {
    return <LoginPage />;
  }

  return (
    <AppShell user={sessionQuery.data.user}>
      <HomePage />
    </AppShell>
  );
}
