"""Acceptance tests for the console goodbye feature (S1 and S2)."""

from __future__ import annotations

import subprocess
import sys
import unittest


class AcceptanceTest(unittest.TestCase):
    def run_cli(self, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, "hello.py", *args],
            capture_output=True,
            text=True,
            check=False,
        )

    def test_s1_cli_goodbye_with_name(self) -> None:
        result = self.run_cli("--goodbye", "Bob")
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "Goodbye, Bob!\n")

    def test_s2_cli_goodbye_default_and_trim(self) -> None:
        cases = (
            (("--goodbye",), "Goodbye, world!\n"),
            (("--goodbye", "   "), "Goodbye, world!\n"),
            (("--goodbye", "   Bob   "), "Goodbye, Bob!\n"),
        )
        for args, expected in cases:
            with self.subTest(args=args):
                result = self.run_cli(*args)
                self.assertEqual(result.returncode, 0)
                self.assertEqual(result.stdout, expected)


if __name__ == "__main__":
    unittest.main()
