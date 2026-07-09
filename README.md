# LifeOS

> Personal operating system for life management, digital memory and
> better decisions.

## Current Status

-   **Version:** `0.1.0-alpha`
-   **Status:** Active development
-   **Stage:** Backend foundation

## Core Idea

LifeOS is a personal digital memory that connects:

-   Identity
-   Timeline
-   Goals
-   Tasks
-   Health
-   Finance
-   Knowledge
-   Documents
-   AI recommendations

### Product Formula

``` text
Facts → Analysis → Recommendations
```

## Current Features

### Backend

-   Django
-   Django REST Framework
-   PostgreSQL
-   Redis
-   Docker Compose
-   Custom User
-   Profile API
-   Timeline API
-   Goals API
-   Ruff
-   Pytest

## API

``` text
GET    /api/health/
GET    /api/profile/
PATCH  /api/profile/
GET    /api/timeline/
GET    /api/goals/
POST   /api/goals/
GET    /api/goals/<uuid>/
PATCH  /api/goals/<uuid>/
DELETE /api/goals/<uuid>/
```

## Tech Stack

-   Python 3.13
-   Django 5.2
-   DRF
-   PostgreSQL
-   Redis
-   Docker

## Project Structure

``` text
lifeos/
├── backend/
├── frontend/
├── infrastructure/
├── docs/
├── docker-compose.yml
├── README.md
├── ROADMAP.md
└── CHANGELOG.md
```

## Development

``` bash
docker compose up --build
docker compose exec backend python backend/manage.py migrate
docker compose exec backend pytest backend
docker compose exec backend ruff check backend
```

## Principles

1.  Product value first.
2.  Thin views.
3.  Services for business logic.
4.  Selectors for reusable queries.
5.  Timeline stores meaningful user events.
6.  Tests for core behavior.
