"""Tests for the Hello World fixture application."""

from __future__ import annotations

import subprocess
import sys
import unittest

from hello import hello


class HelloTest(unittest.TestCase):
    def test_hello_defaults_to_world(self) -> None:
        self.assertEqual(hello(), "Hello, world!")

    def test_hello_uses_given_name(self) -> None:
        self.assertEqual(hello("Alice"), "Hello, Alice!")

    def test_hello_trims_blank_name_to_world(self) -> None:
        self.assertEqual(hello("   "), "Hello, world!")

    def test_cli_prints_greeting(self) -> None:
        result = subprocess.run(
            [sys.executable, "hello.py", "Bob"],
            capture_output=True,
            text=True,
            check=True,
        )
        self.assertEqual(result.stdout.strip(), "Hello, Bob!")


if __name__ == "__main__":
    unittest.main()
