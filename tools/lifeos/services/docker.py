from __future__ import annotations

import json

from tools.lifeos.config import LifeOSConfig
from tools.lifeos.models import CheckResult, CheckStatus
from tools.lifeos.services.process import run_command

EXPECTED_SERVICES = ("backend", "frontend", "postgres", "redis")


def check_docker() -> CheckResult:
    result = run_command(
        ["docker", "version", "--format", "{{.Server.Version}}"]
    )
    if not result.succeeded:
        return CheckResult("Docker", CheckStatus.ERROR, result.stderr)
    return CheckResult("Docker", CheckStatus.OK, f"Server {result.stdout}")


def check_compose() -> CheckResult:
    result = run_command(["docker", "compose", "version", "--short"])
    if not result.succeeded:
        return CheckResult("Docker Compose", CheckStatus.ERROR, result.stderr)
    return CheckResult("Docker Compose", CheckStatus.OK, result.stdout)


def get_service_results(config: LifeOSConfig) -> list[CheckResult]:
    result = run_command(
        [
            "docker",
            "compose",
            "-f",
            str(config.compose_file),
            "ps",
            "--format",
            "json",
        ],
        cwd=config.project_root,
    )
    if not result.succeeded:
        return [
            CheckResult(
                "Docker services",
                CheckStatus.ERROR,
                result.stderr or "Не удалось прочитать Compose.",
            )
        ]

    services = _parse_compose_output(result.stdout)
    results: list[CheckResult] = []

    for service_name in EXPECTED_SERVICES:
        service = services.get(service_name)
        if service is None:
            results.append(
                CheckResult(
                    service_name,
                    CheckStatus.ERROR,
                    "Контейнер не найден.",
                )
            )
            continue

        state = str(service.get("State", "")).lower()
        health = str(service.get("Health", "")).lower()

        if state != "running":
            results.append(
                CheckResult(
                    service_name,
                    CheckStatus.ERROR,
                    f"state={state or 'unknown'}",
                )
            )
        elif health and health != "healthy":
            results.append(
                CheckResult(
                    service_name,
                    CheckStatus.WARNING,
                    f"running, health={health}",
                )
            )
        else:
            results.append(
                CheckResult(service_name, CheckStatus.OK, "running")
            )
    return results


def _parse_compose_output(output: str) -> dict[str, dict]:
    if not output:
        return {}

    try:
        parsed = json.loads(output)
    except json.JSONDecodeError:
        rows = [json.loads(line) for line in output.splitlines() if line.strip()]
    else:
        rows = parsed if isinstance(parsed, list) else [parsed]

    return {
        str(row.get("Service")): row
        for row in rows
        if row.get("Service")
    }
