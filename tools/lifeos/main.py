from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence

from tools.lifeos.commands import doctor, status, version
from tools.lifeos.config import LifeOSConfig


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="lifeos",
        description="Консоль управления платформой LifeOS.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("doctor", help="Полная диагностика окружения.")
    subparsers.add_parser("status", help="Состояние сервисов.")
    subparsers.add_parser("version", help="Версия и Git SHA.")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    config = LifeOSConfig.load()
    handlers = {
        "doctor": doctor.run,
        "status": status.run,
        "version": version.run,
    }
    return handlers[args.command](config)


if __name__ == "__main__":
    sys.exit(main())
