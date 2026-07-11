from __future__ import annotations

import os

from tools.lifeos.config import find_project_root


def read_version() -> str:
    version_file = find_project_root() / "VERSION"
    try:
        return version_file.read_text(encoding="utf-8").strip()
    except FileNotFoundError:
        return os.getenv("APP_VERSION", "unknown")
