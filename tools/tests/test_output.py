import unittest

from tools.lifeos.models import CheckResult, CheckStatus
from tools.lifeos.output import exit_code


class ExitCodeTests(unittest.TestCase):
    def test_zero_without_errors(self):
        results = [
            CheckResult("Docker", CheckStatus.OK, "ok"),
            CheckResult("Git", CheckStatus.WARNING, "dirty"),
        ]
        self.assertEqual(exit_code(results), 0)

    def test_one_with_error(self):
        results = [
            CheckResult("Backend", CheckStatus.ERROR, "down"),
        ]
        self.assertEqual(exit_code(results), 1)


if __name__ == "__main__":
    unittest.main()
