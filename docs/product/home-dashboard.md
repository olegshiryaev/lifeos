# Home Dashboard

Home is the main daily screen of LifeOS.

It answers one question:

> What is important for me right now?

## Purpose

Home helps the user start the day calmly, understand priorities, and
quickly return to what matters.

## Home v0.1 blocks

1.  Greeting
2.  Focus
3.  Today
4.  Goals
5.  Timeline
6.  Quick Actions

## Principles

-   Show only what matters today.
-   Avoid long lists.
-   Avoid complex analytics.
-   Prefer calm clarity over information density.
-   Home should be useful in the morning and in the evening.

## Greeting

Shows a personal greeting and current date.

Example:

``` text
Доброе утро, Олег
Пятница, 10 июля
```

## Focus

Shows the main focus of the day.

For v0.1 this can be empty.

Future sources:

-   pinned task
-   selected daily focus
-   AI suggestion
-   unfinished important task

## Today

Shows a short summary of the day.

Initial fields:

-   tasks count
-   calendar events count
-   habits count

For v0.1 tasks, events and habits may return zero until modules are
implemented.

## Goals

Shows progress across goals.

Initial fields:

-   active goals count
-   completed goals count
-   completion rate

## Timeline

Shows recent LifeOS events.

Initial source:

-   TimelineEvent

Only latest events are shown.

## Quick Actions

Shows fast entry points for common actions.

Initial actions:

-   task
-   goal
-   note

## What Home is not

Home is not:

-   a full calendar
-   a task manager
-   a goal management page
-   an analytics dashboard
-   a settings page