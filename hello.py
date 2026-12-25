"""Minimal Hello World application used by the Agent Kit integration fixture."""

from __future__ import annotations

import sys


def hello(name: str = "world") -> str:
    """Return a friendly greeting for the given name."""
    cleaned = name.strip() or "world"
    return f"Hello, {cleaned}!"


def goodbye(name: str = "world") -> str:
    """Return a friendly farewell for the given name."""
    cleaned = name.strip() or "world"
    return f"Goodbye, {cleaned}!"


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    if args and args[0] == "--goodbye":
        print(goodbye(args[1] if len(args) > 1 else "world"))
        return 0
    print(hello(args[0] if args else "world"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
