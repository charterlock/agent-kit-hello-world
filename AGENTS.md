# AGENTS.md

## Project conventions

- Language: Python 3 (standard library only, no third-party dependencies).
- Keep functions small and explicit; public behavior covered by tests.
- Tests: `python3 -m unittest discover -s . -p 'test_*.py'`.
- Never commit generated traces, `.agentkit/`, virtual environments or bytecode caches.
- Mission branches and worktrees are local and temporary; the runner never pushes or merges.
