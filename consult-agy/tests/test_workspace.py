from pathlib import Path

import consult_agy as ca
import pytest
from conftest import git, init_repo


@pytest.fixture
def dest(tmp_path: Path) -> Path:
    return tmp_path / "copy"


def test_copy_includes_tracked_and_untracked(repo, dest):
    (repo / "sub").mkdir()
    (repo / "sub" / "new.bin").write_bytes(b"\x00\xff")
    ca.copy_project(repo, dest)
    assert (dest / "app.py").read_bytes() == (repo / "app.py").read_bytes()
    assert (dest / "sub" / "new.bin").read_bytes() == b"\x00\xff"
    assert not (dest / ".git").exists()


def test_copy_leaves_out_ignored(repo, dest):
    (repo / ".gitignore").write_text(".env\n")
    (repo / ".env").write_text("KEY=1\n")
    ca.copy_project(repo, dest)
    assert (dest / ".gitignore").exists()
    assert not (dest / ".env").exists()


def test_copy_skips_escaping_symlinks(repo, dest):
    (repo.parent / "outside").write_text("private\n")
    (repo / "absolute").symlink_to(repo / "app.py")
    (repo / "escape").symlink_to("../outside")
    (repo / "a" / "b").mkdir(parents=True)
    (repo / "a" / "b" / "up").symlink_to("../..")
    (repo / "a" / "b" / "multihop").symlink_to("up/../../outside")
    (repo / "inside").symlink_to("app.py")
    ca.copy_project(repo, dest)
    assert not (dest / "absolute").is_symlink()
    assert not (dest / "escape").is_symlink()
    assert not (dest / "a" / "b" / "multihop").is_symlink()
    assert (dest / "inside").is_symlink()
    assert (dest / "inside").read_text() == "value = 1\n"


def test_copy_skips_deleted_tracked_file(repo, dest):
    (repo / "app.py").unlink()
    ca.copy_project(repo, dest)
    assert dest.is_dir()
    assert not (dest / "app.py").exists()


def test_root_from_subdirectory(repo):
    (repo / "sub").mkdir()
    assert ca.repo_root(repo / "sub") == repo


def test_root_outside_git(tmp_path):
    with pytest.raises(ca.RequestError, match="not a git repository"):
        ca.repo_root(tmp_path)


def test_diff_has_edits_staged_and_untracked(repo):
    (repo / "app.py").write_text("value = 222\n")
    (repo / "staged.py").write_text("staged = 333\n")
    git(repo, "add", "staged.py")
    (repo / "untracked.py").write_text("untracked = 444\n")
    diff = ca.collect_diff(repo, None)
    assert "+value = 222" in diff
    assert "+staged = 333" in diff
    assert "+untracked = 444" in diff


def test_diff_leaves_index_alone(repo):
    (repo / "untracked.py").write_text("x = 1\n")
    status = git(repo, "status", "--porcelain")
    index = (repo / ".git" / "index").read_bytes()
    ca.collect_diff(repo, None)
    assert (repo / ".git" / "index").read_bytes() == index
    assert git(repo, "status", "--porcelain") == status


def test_diff_preserves_staged_edit_when_working_tree_reverts_it(repo):
    app = repo / "app.py"
    original = app.read_text()
    app.write_text("value = 222\n")
    git(repo, "add", "app.py")
    app.write_text(original)
    staged, unstaged = ca.collect_diff(repo, None).split(
        "=== Unstaged changes (including untracked files) ==="
    )
    assert "+value = 222" in staged
    assert "-value = 222" in unstaged
    assert "+value = 1" in unstaged


def test_diff_since_base(repo):
    git(repo, "checkout", "-q", "-b", "feature")
    (repo / "committed.py").write_text("committed = 1\n")
    git(repo, "add", ".")
    git(repo, "commit", "-q", "-m", "feature")
    git(repo, "checkout", "-q", "main")
    (repo / "later.py").write_text("later = 1\n")
    git(repo, "add", ".")
    git(repo, "commit", "-q", "-m", "later")
    git(repo, "checkout", "-q", "feature")
    (repo / "app.py").write_text("value = 222\n")
    diff = ca.collect_diff(repo, "main")
    assert "+committed = 1" in diff
    assert "+value = 222" in diff
    assert "later" not in diff


@pytest.mark.parametrize("has_commit", [False, True])
def test_diff_leaves_out_untracked_nested_repo(repo, has_commit):
    nested = init_repo(repo / "nested")
    (nested / "inner.py").write_text("inner = 1\n")
    if has_commit:
        git(nested, "add", ".")
        git(nested, "commit", "-q", "-m", "inner")
    assert ca.collect_diff(repo, None) == ""
    (repo / "[odd] name.py").write_text("odd = 1\n")
    diff = ca.collect_diff(repo, None)
    assert "+odd = 1" in diff
    assert "nested" not in diff


def test_diff_without_commits(tmp_path):
    root = init_repo(tmp_path / "empty")
    (root / "first.py").write_text("first = 1\n")
    assert "+first = 1" in ca.collect_diff(root, None)


@pytest.mark.parametrize("base", ["no-such-ref", "--output=oops"])
def test_diff_unknown_base(repo, base):
    with pytest.raises(ca.RequestError, match=base):
        ca.collect_diff(repo, base)
    assert not (repo / "oops").exists()
