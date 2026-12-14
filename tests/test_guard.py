"""Tests for the real-state write guard in conftest.py."""

from pathlib import Path
import shutil

REPO_ROOT = Path(__file__).resolve().parents[1]


def test_guard_allows_directory_relative_removals_in_temporary_trees(tmp_path, monkeypatch):
    # shutil.rmtree removes entries relative to directory descriptors, reporting bare names to audit hooks.
    monkeypatch.chdir(REPO_ROOT)
    tree = tmp_path / "tree"
    (tree / "src").mkdir(parents=True)
    (tree / "pyproject.toml").write_text("", encoding="utf-8")
    (tree / "src" / "cli.py").write_text("", encoding="utf-8")
    shutil.rmtree(tree)
    assert not tree.exists()
