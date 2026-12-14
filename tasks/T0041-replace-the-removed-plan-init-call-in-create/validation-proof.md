## Walkthrough & Validation

Paths are shortened to `{{project-root}}` (the repository) and `{{scratch-dir}}` (a temporary directory).

### Key Changes
- `create` runs `plan project init --store branch`; `plan init` was removed from plan.
- README.md, AGENTS.md, docs/requirements.md and the tests now name `plan project init`.
- `tests/conftest.py`: the write guard resolves directory-descriptor-relative paths, fixing a false positive.
  `shutil.rmtree` reports bare names with a `dir_fd`, which the guard resolved against the repository.
  The failure already showed on unmodified `main`: `51 passed, 1 error`.

### Command Validity
`plan project init --help` (exit 0) lists the option:

```text
  --store <store>                  where plan data lives: branch (orphan plan branch at .plan/) (default: branch)
```

### Red Phase: Init Command
`.venv/bin/python -m pytest tests/test_scaffold.py tests/test_cli.py -q` after changing only the tests, exit 1:

```text
>       assert document["commands"] == ["git init", "plan project init --store branch"]
E       AssertionError: assert ['git init', ...store branch'] == ['git init', ...store branch']
E         
E         At index 1 diff: 'plan init --store branch' != 'plan project init --store branch'
E         Use -v to get more diff

tests/test_cli.py:336: AssertionError
=========================== short test summary info ============================
FAILED tests/test_scaffold.py::test_plan_project_reports_changes_without_writing
FAILED tests/test_cli.py::test_create_dry_run_reports_changes_without_writing
FAILED tests/test_cli.py::test_create_dry_run_json - AssertionError: assert [...
ERROR tests/test_cli.py::test_invalid_args - Failed: Real-state write guard f...
3 failed, 48 passed, 1 error in 0.62s
```

### Red Phase: Write Guard
`.venv/bin/python -m pytest tests/test_guard.py -q -n0` before the guard fix, exit 1:

```text
            if path.is_relative_to(REAL_HOME) or path.is_relative_to(REPO_ROOT):
                violations.append(str(path))
>               raise PermissionError(f"Real-state write guard blocked: {path}")
E               PermissionError: [Errno None] None: PosixPath('/tmp/pytest-of-dev/pytest-11737/test_guard_allows_directory_re0/tree')

tests/conftest.py:88: PermissionError
=========================== short test summary info ============================
FAILED tests/test_guard.py::test_guard_allows_directory_relative_removals_in_temporary_trees
ERROR tests/test_guard.py::test_guard_allows_directory_relative_removals_in_temporary_trees
1 failed, 1 error in 0.09s
```

### Green Phase: Affected Tests
`.venv/bin/python -m pytest tests/test_scaffold.py tests/test_cli.py tests/test_guard.py -q`, exit 0:

```text
....................................................                     [100%]
52 passed in 0.56s
```

### Full Check
`python scripts/devops.py check`, exit 0, filtered to command and result lines (`Process ID` lines dropped):

```text
Command: {{project-root}}/.venv/bin/python -m ruff check .
All checks passed!
Command: {{project-root}}/.venv/bin/python -m ruff format --check .
23 files already formatted
Command: {{project-root}}/.venv/bin/python -m support_python.tools.lint_markdown check
All 8 markdown files passed linting.
Command: {{project-root}}/.venv/bin/python -m pytest -q
73 passed in 0.55s
Command: {{project-root}}/.venv/bin/python -m pytest -m slow --timeout=120
============================== 27 passed in 2.85s ==============================
[... 116 build lines omitted ...]
Successfully built template_python-3.0.1rc0.tar.gz and template_python-3.0.1rc0-py3-none-any.whl
```

### End-to-End Create
`.venv/bin/myproject create demo -o {{scratch-dir}}`, exit 0, then inspecting the new project:

```text
Created new project at {{scratch-dir}}/demo
$ ls {{scratch-dir}}/demo/.plan
config
PLAN.md
protocols
tasks
$ readlink {{scratch-dir}}/demo/PLAN.md
.plan/PLAN.md
$ git -C {{scratch-dir}}/demo branch -a
+ plan
$ git -C {{scratch-dir}}/demo/.plan log --oneline -3
2fac408 Initialized plan workspace.
```

The demo directory was removed afterwards.
