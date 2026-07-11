from tools.lifeos.models import CheckResult, CheckStatus

STATUS_SYMBOLS = {
    CheckStatus.OK: "[OK]",
    CheckStatus.WARNING: "[WARN]",
    CheckStatus.ERROR: "[FAIL]",
}


def print_heading(title: str) -> None:
    print(title)
    print("=" * len(title))


def print_results(results: list[CheckResult]) -> None:
    width = max((len(result.name) for result in results), default=0)
    for result in results:
        print(
            f"{STATUS_SYMBOLS[result.status]:<6} "
            f"{result.name:<{width}}  {result.details}"
        )


def exit_code(results: list[CheckResult]) -> int:
    return int(
        any(result.status is CheckStatus.ERROR for result in results)
    )
