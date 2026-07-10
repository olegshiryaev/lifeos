const homeDateFormatter = new Intl.DateTimeFormat("ru-RU", {
  day: "numeric",
  month: "long",
});

const taskDateFormatter = new Intl.DateTimeFormat("ru-RU", {
  day: "numeric",
  month: "short",
  year: "numeric",
});

const weekdayDateFormatter = new Intl.DateTimeFormat("ru-RU", {
  weekday: "long",
  day: "numeric",
  month: "long",
});

const timeFormatter = new Intl.DateTimeFormat("ru-RU", {
  hour: "2-digit",
  minute: "2-digit",
});

function parseDateOnly(value: string): Date {
  return new Date(`${value}T00:00:00`);
}

export function formatHomeDate(value: string): string {
  const date = parseDateOnly(value);

  return Number.isNaN(date.getTime())
    ? value
    : homeDateFormatter.format(date);
}

export function formatTaskDate(value: string): string {
  const date = parseDateOnly(value);

  return Number.isNaN(date.getTime())
    ? value
    : taskDateFormatter.format(date);
}

export function formatTaskGroupDate(value: string): string {
  const date = parseDateOnly(value);

  return Number.isNaN(date.getTime())
    ? value
    : weekdayDateFormatter.format(date);
}

export function formatTimelineTime(value: string): string {
  const date = new Date(value);

  return Number.isNaN(date.getTime())
    ? ""
    : timeFormatter.format(date);
}
