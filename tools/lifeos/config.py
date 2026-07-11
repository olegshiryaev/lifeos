from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path


def find_project_root() -> Path:
    current = Path(__file__).resolve()
    for parent in current.parents:
        if (parent / "compose.production.yaml").exists():
            return parent
    raise RuntimeError("Не удалось определить корень проекта LifeOS.")


@dataclass(frozen=True, slots=True)
class LifeOSConfig:
    project_root: Path
    compose_file: Path
    health_url: str
    environment: str

    @classmethod
    def load(cls) -> "LifeOSConfig":
        project_root = find_project_root()
        return cls(
            project_root=project_root,
            compose_file=project_root / "docker-compose.yml",
            health_url=os.getenv(
                "LIFEOS_HEALTH_URL",
                "http://localhost:8000/api/health/",
            ),
            environment=os.getenv("APP_ENVIRONMENT", "development"),
        )
