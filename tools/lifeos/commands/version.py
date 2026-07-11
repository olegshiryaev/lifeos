from tools.lifeos.config import LifeOSConfig
from tools.lifeos.services.git import get_git_identity
from tools.lifeos.services.system import get_platform_name
from tools.lifeos.version import read_version


def run(config: LifeOSConfig) -> int:
    branch, sha = get_git_identity(config)
    print("LifeOS")
    print(f"Version:     {read_version()}")
    print(f"Environment: {config.environment}")
    print(f"Git:         {branch}@{sha}")
    print(f"Platform:    {get_platform_name()}")
    return 0
