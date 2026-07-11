from tools.lifeos.config import LifeOSConfig
from tools.lifeos.output import exit_code, print_heading, print_results
from tools.lifeos.services.docker import (
    check_compose,
    check_docker,
    get_service_results,
)
from tools.lifeos.services.git import check_git
from tools.lifeos.services.health import check_health
from tools.lifeos.services.system import check_python


def run(config: LifeOSConfig) -> int:
    print_heading("LifeOS Doctor")
    results = [
        check_python(),
        check_git(config),
        check_docker(),
        check_compose(),
        *get_service_results(config),
        check_health(config.health_url),
    ]
    print_results(results)
    return exit_code(results)
