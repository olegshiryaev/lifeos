import platform
import sys

from tools.lifeos.models import CheckResult, CheckStatus


def check_python() -> CheckResult:
    status = CheckStatus.OK if sys.version_info >= (3, 11) else CheckStatus.WARNING
    return CheckResult("Python", status, platform.python_version())


def get_platform_name() -> str:
    return f"{platform.system()} {platform.release()}"
