# Agent Kit Hello World

Minimal Python project used as the stable integration fixture for Agent Kit runner
end-to-end tests and new-user onboarding scenarios.

## Run the tests

```bash
python3 -m unittest discover -s . -p 'test_*.py'
```

## Run the app

```bash
python3 hello.py
python3 hello.py Alice
```

## Fixture contract

- `main` is the stable baseline; integration tests must clone a pinned tag (for example
  `fixture-v1`) or pinned commit and work in a temporary local worktree/branch.
- The Agent Kit runner never pushes or merges; test artifacts stay local and temporary.
- `.agentkit/` is ignored: runner traces and evidence never enter Git.
- Do not commit secrets or generated traces in this repository.
