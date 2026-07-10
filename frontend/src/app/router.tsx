import {
  createRootRoute,
  createRoute,
  createRouter,
  redirect,
} from "@tanstack/react-router";

import { Root } from "@/app/Root";
import { HomePage } from "@/features/home/HomePage";
import { TodayHabitsPage } from "@/features/habits/pages/TodayHabitsPage";
import { CompletedTasksPage } from "@/features/tasks/pages/CompletedTasksPage";
import { InboxTasksPage } from "@/features/tasks/pages/InboxTasksPage";
import { TodayTasksPage } from "@/features/tasks/pages/TodayTasksPage";
import { UpcomingTasksPage } from "@/features/tasks/pages/UpcomingTasksPage";

const rootRoute = createRootRoute({
  component: Root,
});

const homeRoute = createRoute({
  getParentRoute: () => rootRoute,
  path: "/",
  component: HomePage,
});

const tasksRoute = createRoute({
  getParentRoute: () => rootRoute,
  path: "/tasks",
  beforeLoad: () => {
    throw redirect({
      to: "/tasks/today",
    });
  },
});

const tasksTodayRoute = createRoute({
  getParentRoute: () => rootRoute,
  path: "/tasks/today",
  component: TodayTasksPage,
});

const tasksInboxRoute = createRoute({
  getParentRoute: () => rootRoute,
  path: "/tasks/inbox",
  component: InboxTasksPage,
});

const tasksUpcomingRoute = createRoute({
  getParentRoute: () => rootRoute,
  path: "/tasks/upcoming",
  component: UpcomingTasksPage,
});

const tasksCompletedRoute = createRoute({
  getParentRoute: () => rootRoute,
  path: "/tasks/completed",
  component: CompletedTasksPage,
});

const habitsRoute = createRoute({
  getParentRoute: () => rootRoute,
  path: "/habits",
  beforeLoad: () => {
    throw redirect({
      to: "/habits/today",
    });
  },
});

const habitsTodayRoute = createRoute({
  getParentRoute: () => rootRoute,
  path: "/habits/today",
  component: TodayHabitsPage,
});

const routeTree = rootRoute.addChildren([
  homeRoute,
  tasksRoute,
  tasksTodayRoute,
  tasksInboxRoute,
  tasksUpcomingRoute,
  tasksCompletedRoute,
  habitsRoute,
  habitsTodayRoute,
]);

export const router = createRouter({
  routeTree,
  defaultPreload: "intent",
  scrollRestoration: true,
});

declare module "@tanstack/react-router" {
  interface Register {
    router: typeof router;
  }
}