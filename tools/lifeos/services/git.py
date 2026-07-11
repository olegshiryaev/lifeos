from tools.lifeos.config import LifeOSConfig
from tools.lifeos.models import CheckResult, CheckStatus
from tools.lifeos.services.process import run_command


def check_git(config: LifeOSConfig) -> CheckResult:
    branch = run_command(
        ["git", "branch", "--show-current"],
        cwd=config.project_root,
    )
    sha = run_command(
        ["git", "rev-parse", "--short", "HEAD"],
        cwd=config.project_root,
    )
    status = run_command(
        ["git", "status", "--porcelain"],
        cwd=config.project_root,
    )
    if not branch.succeeded or not sha.succeeded:
        return CheckResult(
            "Git",
            CheckStatus.ERROR,
            "Git-репозиторий недоступен.",
        )

    dirty = bool(status.stdout)
    return CheckResult(
        "Git",
        CheckStatus.WARNING if dirty else CheckStatus.OK,
        f"{branch.stdout}@{sha.stdout}"
        + (" — есть незакоммиченные изменения" if dirty else ""),
    )


def get_git_identity(config: LifeOSConfig) -> tuple[str, str]:
    branch = run_command(
        ["git", "branch", "--show-current"],
        cwd=config.project_root,
    )
    sha = run_command(
        ["git", "rev-parse", "--short", "HEAD"],
        cwd=config.project_root,
    )
    return (
        branch.stdout if branch.succeeded else "unknown",
        sha.stdout if sha.succeeded else "unknown",
    )
