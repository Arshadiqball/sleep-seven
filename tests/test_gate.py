import contextlib
import importlib.util
import io
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills" / "sleep-seven" / "scripts" / "check.py"
EXAMPLE = ROOT / "skills" / "sleep-seven" / "examples" / "input.json"


def load():
    spec = importlib.util.spec_from_file_location("gate_sleep_seven", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class GateTests(unittest.TestCase):
    def test_example_passes(self):
        result = load().check(json.loads(EXAMPLE.read_text(encoding="utf-8")))
        self.assertTrue(result["pass"], result["violations"])

    def test_hard_rule(self):
        packet = {'summary': 'This was enough sleep.',
 'nights': [{'hours': 6, 'bedtime': '00:30'},
            {'hours': 6.5, 'bedtime': '00:10'},
            {'hours': 7, 'bedtime': '23:40'},
            {'hours': 6, 'bedtime': '01:00'},
            {'hours': 5.5, 'bedtime': '01:20'},
            {'hours': 8, 'bedtime': '23:00'},
            {'hours': 6, 'bedtime': '00:00'}]}
        result = load().check(packet)
        self.assertFalse(result["pass"])
        self.assertTrue(any("median" in item for item in result["violations"]), result["violations"])

    def test_cli_usage(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(load().main([]), 2)


if __name__ == "__main__":
    unittest.main()
