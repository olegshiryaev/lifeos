import json
import urllib.error
import urllib.request

from tools.lifeos.models import CheckResult, CheckStatus


def check_health(url: str) -> CheckResult:
    try:
        with urllib.request.urlopen(url, timeout=5) as response:
            body = response.read().decode("utf-8")
    except urllib.error.URLError as error:
        return CheckResult(
            "Backend API",
            CheckStatus.ERROR,
            str(error.reason),
        )

    if response.status != 200:
        return CheckResult(
            "Backend API",
            CheckStatus.ERROR,
            f"HTTP {response.status}",
        )

    try:
        payload = json.loads(body)
    except json.JSONDecodeError:
        return CheckResult(
            "Backend API",
            CheckStatus.WARNING,
            "HTTP 200, но ответ не JSON.",
        )

    return CheckResult(
        "Backend API",
        CheckStatus.OK if payload.get("status") == "ok" else CheckStatus.WARNING,
        f"{payload.get('service', 'LifeOS')} {payload.get('version', '')}".strip(),
    )
