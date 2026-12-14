---
id: T0041
owner: "@claude-code"
needs: []
branch: —
worktree: —
status: completed
started_at: "2026-12-14T22:40:37Z"
ended_at: "2026-12-14T22:44:51Z"
review: agent
preview: none
protocol: standard
review_status: approved
review_round: 1
review_requested_at: "2026-12-14T22:43:58Z"
reviewed_by: "@gemini"
review_session: antigravity-20261214-682a5f
completion-commit: e698d426df07049f273e1f98950a65cb3fe2defe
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
- [x] **[Verify]**    Run the tests and confirm they fail on the old command.
- [x] **[Implement]** Replace the init command in scaffold.py and every documentation mention.
- [x] **[Verify]**    Run devops check and a real create into a temporary directory.
- [x] **[Doc]**       Add a CHANGELOG.md fix entry.
- [x] **[Review]**    Obtain review approval of the finished work before completion.

## Execution Log
- [2026-12-14] **[Doc]**
  Companion task file scaffolded at task creation.

- [2026-12-14] **[Decided]**
  Fixed a pre-existing conftest write-guard false positive from shutil.rmtree dir_fd removals, since it failed devops check on main; splitting would leave this task unverifiable.
  - Undeclared files: tests/conftest.py, tests/test_guard.py (added).

- [2026-12-14] **[Decided]**
  Kept the plan-managed AGENTS.md marker comment naming plan init, since plan owns that block.

- [2026-12-14] **[Verify]**
  devops check passed: 73 fast and 27 slow tests; real create produced a .plan store and PLAN.md link.

- [2026-12-14] **[Verify]**
  Recorded task outcomes.
  - Files touched: 7.
  - Lines touched: 48.
  - Reopenings: 0.

- [2026-12-14] **[Review]**
  Round 1 requested (mode: agent).

- [2026-12-14] **[Review]**
  Round 1 approved by @gemini: Approved.
  - Findings: [review-findings-1.md](T0041-replace-the-removed-plan-init-call-in-create/review-findings-1.md).

- [2026-12-14] **[Complete]**
  Made create run plan project init --store branch, updated docs and tests, and fixed the conftest write-guard false positive; approved by @gemini.

