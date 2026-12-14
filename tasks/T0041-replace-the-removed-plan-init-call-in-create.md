---
id: T0041
owner: "@claude-code"
needs: []
branch: —
worktree: —
status: active
started_at: "2026-12-14T22:40:37Z"
ended_at: —
review: agent
preview: none
protocol: standard
---
# T0041: Replace the removed plan init call in create, its docs and tests with plan project init --store branch

## Goals
`create` runs `plan init --store branch`, which plan removed; it now fails, rolling back the new project.
Run `plan project init --store branch` instead, in `_INIT_COMMANDS` of `scaffold.py`.
Update every mention, in README.md, AGENTS.md, docs/requirements.md and the dry-run output, plus tests.
Completion check: `python scripts/devops.py check`, then `myproject create demo -o {{tmp}}` succeeds.
Size estimate: 6 files, 40 lines

### Declared Files
- src/myproject/scaffold.py
- tests/test_scaffold.py
- tests/test_cli.py
- README.md
- AGENTS.md
- docs/requirements.md

## Task Execution Steps
- [x] **[Implement]** Change the expected init command in the scaffold and CLI tests to plan project init.
- [ ] **[Verify]**    Run the tests and confirm they fail on the old command.
- [ ] **[Implement]** Replace the init command in scaffold.py and every documentation mention.
- [ ] **[Verify]**    Run devops check and a real create into a temporary directory.
- [ ] **[Doc]**       Add a CHANGELOG.md fix entry.
- [ ] **[Review]**    Obtain review approval of the finished work before completion.

## Execution Log
- [2026-12-14] **[Doc]**
  Companion task file scaffolded at task creation.
