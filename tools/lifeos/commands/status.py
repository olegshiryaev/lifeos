from tools.lifeos.config import LifeOSConfig
from tools.lifeos.output import exit_code, print_heading, print_results
from tools.lifeos.services.docker import get_service_results
from tools.lifeos.services.health import check_health


def run(config: LifeOSConfig) -> int:
    print_heading("LifeOS Status")
    results = [
        *get_service_results(config),
        check_health(config.health_url),
    ]
    print_results(results)
    return exit_code(results)
