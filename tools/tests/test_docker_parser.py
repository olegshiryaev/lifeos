import unittest

from tools.lifeos.services.docker import _parse_compose_output


class ComposeParserTests(unittest.TestCase):
    def test_json_array(self):
        output = (
            '[{"Service":"backend","State":"running"},'
            '{"Service":"redis","State":"running"}]'
        )
        services = _parse_compose_output(output)
        self.assertEqual(services["backend"]["State"], "running")

    def test_json_lines(self):
        output = (
            '{"Service":"backend","State":"running"}\n'
            '{"Service":"frontend","State":"exited"}'
        )
        services = _parse_compose_output(output)
        self.assertEqual(services["frontend"]["State"], "exited")


if __name__ == "__main__":
    unittest.main()
