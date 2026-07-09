# Changelog

All notable changes to LifeOS will be documented in this file.

The format is inspired by Keep a Changelog.

---

## [0.1.0-alpha] — Unreleased

### Added

- Docker Compose infrastructure.
- PostgreSQL service.
- Redis service.
- Django backend.
- Django REST Framework.
- OpenAPI documentation via drf-spectacular.
- Health Check API.
- Split settings structure.
- Common base models.
- Custom User model.
- Profile model and Profile API.
- TimelineEvent model.
- Timeline API.
- TimelineService for recording events.
- Goal model.
- Goals API.
- Ruff configuration.
- Pytest configuration.
- Initial backend tests.

### Changed

- API files moved into `api/` packages.
- Timeline query logic moved into selector.

### Fixed

- Ruff configuration excludes Django migrations.
- Removed SQLite database from repository.