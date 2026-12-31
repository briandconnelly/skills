# ruff: noqa: PLR2004 - exit codes and fixture values read best as literals
import io
import json
import os
import re
import signal
import subprocess
import sys
import time
from pathlib import Path

import consult_agy as ca
import pytest
from conftest import git

RUN_KEYS = {
    "type",
    "id",
    "time",
    "command",
    "project",
    "model",
    "agy_version",
    "duration",
    "tokens",
    "outcome",
}


@pytest.fixture
def run(repo, fake_agy, tmp_path, monkeypatch, capsys):  # noqa: ARG001
    monkeypatch.chdir(repo)
    monkeypatch.setattr(ca.tempfile, "tempdir", str(tmp_path))

    def go(*argv: str, stdin: str = ""):
        stream = io.TextIOWrapper(io.BytesIO(stdin.encode()), encoding="utf-8")
        monkeypatch.setattr(sys, "stdin", stream)
        code = ca.main(list(argv))
        captured = capsys.readouterr()
        return code, captured.out, captured.err

    return go


@pytest.fixture
def prepare(run):
    def create(*argv, stdin=""):
        code, out, _ = run(*argv, stdin=stdin)
        assert code == 0
        return Path(out.splitlines()[-1].removeprefix("Snapshot: "))

    return create


@pytest.fixture
def ask(prepare, run):
    """Prepare a request, then send it."""

    def go(*argv, stdin=""):
        return run("send", str(prepare(*argv, stdin=stdin)))

    return go


@pytest.fixture
def log(tmp_path) -> Path:
    return tmp_path / "state" / "consult-agy" / "log.jsonl"


def entries(log: Path) -> list[dict]:
    return [json.loads(line) for line in log.read_text().splitlines()]


def run_id(out: str) -> str:
    found = re.search(r"Run ID: (\S+)", out)
    assert found
    return found[1]


def test_consult_answers(ask, fake_agy):
    code, out, _ = ask("consult", stdin="Is QUESTION right?")
    assert code == 0
    assert "The answer." in out
    assert run_id(out)
    argv = fake_agy.call["argv"]
    assert "--sandbox" in argv
    assert "--disable-slash-commands" in argv
    for flag, value in {
        "--output-format": "json",
        "--print-timeout": "600s",
        "--model": "gemini-4-neon-high",
    }.items():
        assert argv[argv.index(flag) + 1] == value
    assert "Is QUESTION right?" in fake_agy.call["stdin"]
    assert "QUESTION" not in " ".join(argv)


def test_model_override(ask, fake_agy):
    ask("consult", "--model", "gemini-helium-high", stdin="q")
    argv = fake_agy.call["argv"]
    assert argv[argv.index("--model") + 1] == "gemini-helium-high"


def test_never_uses_unsafe_modes(ask, fake_agy):
    ask("consult", stdin="q")
    assert "--mode" not in fake_agy.call["argv"]
    assert "--dangerously-skip-permissions" not in fake_agy.call["argv"]


@pytest.mark.parametrize("code", [0, 1])
def test_runs_in_copy_and_deletes_it(ask, fake_agy, repo, code):
    fake_agy.answers("hi", code=code)
    assert ask("consult", stdin="q")[0] == code
    cwd = Path(fake_agy.call["cwd"])
    assert "app.py" in fake_agy.call["files"]
    assert cwd != repo
    assert not cwd.exists()


def test_edit_in_copy_leaves_repo_unchanged(ask, fake_agy, repo):
    fake_agy.answers("hi", edits={"app.py": "broken"})
    assert ask("consult", stdin="q")[0] == 0
    assert (repo / "app.py").read_text() == "value = 1\n"


def test_empty_answer_fails(ask, fake_agy):
    fake_agy.answers(" \n", denied=["Bash"])
    code, out, err = ask("consult", stdin="q")
    assert code == 1
    assert "empty answer" in err
    assert "Bash" in err
    assert out == ""


@pytest.mark.parametrize(
    ("result", "reason"),
    [
        ({"stdout": "", "stderr": "exploded", "code": 3}, "exploded"),
        ({"stdout": '{"status":"ERROR","error":"no quota"}'}, "no quota"),
        ({"stdout": "not json"}, "unreadable"),
        ({"stdout": "[]"}, "unreadable"),
        ({"stdout": '{"status":"SUCCESS","response":7}'}, "empty answer"),
    ],
)
def test_other_failures(ask, fake_agy, result, reason):
    fake_agy.returns(**result)
    code, _, err = ask("consult", stdin="q")
    assert code == 1
    assert reason in err


def test_answer_with_denied_tool_warns(ask, fake_agy):
    fake_agy.answers("partial", denied=["Bash"])
    code, out, err = ask("consult", stdin="q")
    assert code == 0
    assert "partial" in out
    assert "Bash" in err


def is_running(pid: int) -> bool:
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    return True


def test_agy_does_not_see_real_path(ask, fake_agy, repo, monkeypatch):
    monkeypatch.setenv("PWD", str(repo))
    ask("consult", stdin="q")
    assert fake_agy.call["pwd"] == fake_agy.call["cwd"]


def test_timeout(fake_agy, tmp_path, monkeypatch):
    monkeypatch.setattr(ca, "KILL_GRACE", 0)
    fake_agy.answers("late", delay=20)
    started = time.monotonic()
    result = ca.run_agy("q", tmp_path, "m", timeout=1)
    assert time.monotonic() - started < 10
    assert not result.ok
    assert "timed out" in result.reason
    assert not is_running(fake_agy.call["pid"])


def test_agy_missing(ask, fake_agy, monkeypatch):
    (fake_agy.home / "agy").unlink()
    monkeypatch.setenv("PATH", "/usr/bin:/bin")
    code, _, err = ask("consult", stdin="q")
    assert code == 1
    assert "agy not found" in err


@pytest.mark.parametrize("existing", [".consult-agy", ".consult-agy/changes.diff"])
def test_review_puts_diff_in_unique_file(ask, fake_agy, repo, existing):
    original = repo / existing
    original.parent.mkdir(exist_ok=True)
    original.write_text("existing project content\n")
    (repo / "app.py").write_text("value = 98765\n")
    assert ask("review", stdin="Check FOCUS")[0] == 0
    call = fake_agy.call
    (patch,) = [name for name in call["files"] if name.startswith(".consult-agy-")]
    assert "+value = 98765" in call["files"][patch]
    assert patch in call["stdin"]
    assert "98765" not in call["stdin"]
    assert "Check FOCUS" in call["stdin"]
    assert call["files"][existing] == "existing project content\n"
    assert original.read_text() == "existing project content\n"


def test_prepare_review_inspects_and_sends_same_files(prepare, run, fake_agy, repo, log):
    (repo / ".gitignore").write_text("app.py\nignored.txt\n")
    (repo / "ignored.txt").write_text("ignored data\n")
    (repo / "app.py").write_text("value = 2\n")
    git(repo, "add", "app.py")
    (repo / "app.py").write_text("value = 3\n")
    snapshot = prepare("review", stdin="Check these changes")
    assert not fake_agy.called
    assert not log.exists()
    copy = snapshot / "project"
    assert (copy / "app.py").read_text() == "value = 3\n"
    assert not (copy / "ignored.txt").exists()
    (patch,) = copy.glob(".consult-agy-*/changes.diff")
    diff = patch.read_text()
    assert "=== Staged changes ===" in diff
    assert "+value = 2" in diff
    assert "=== Unstaged changes (including untracked files) ===" in diff
    assert "+value = 3" in diff
    prompt = (snapshot / "prompt.txt").read_text()
    assert str(patch.relative_to(copy)) in prompt
    assert "Check these changes" in prompt
    (repo / "app.py").write_text("value = 4\n")
    assert run("send", str(snapshot))[0] == 0
    assert fake_agy.call["files"]["app.py"] == "value = 3\n"
    assert fake_agy.call["files"][str(patch.relative_to(copy))] == diff
    assert fake_agy.call["stdin"] == prompt
    assert not Path(fake_agy.call["cwd"]).exists()
    assert not snapshot.exists()
    assert run("send", str(snapshot))[0] == 2


def test_agy_cannot_find_the_request_file(prepare, run, fake_agy):
    snapshot = prepare("consult", stdin="q")
    assert run("send", str(snapshot))[0] == 0
    assert "project" in fake_agy.call["parent"]
    assert "request.json" not in fake_agy.call["parent"]


def _snapshot_like(path: Path, request: bool = True) -> Path:
    (path / "project").mkdir(parents=True)
    (path / "prompt.txt").write_text("q")
    if request:
        (path / "request.json").write_text(
            json.dumps({"root": str(path), "command": "consult", "model": "m"})
        )
    return path


def _outside_tempdir(tmp: Path) -> Path:
    return _snapshot_like(tmp / "elsewhere" / "consult-agy-x")


def _wrong_prefix(tmp: Path) -> Path:
    return _snapshot_like(tmp / "other-x")


def _already_claimed(tmp: Path) -> Path:
    return _snapshot_like(tmp / "consult-agy-x.active")


def _symlink(tmp: Path) -> Path:
    link = tmp / "consult-agy-link"
    link.symlink_to(_snapshot_like(tmp / "consult-agy-x"))
    return link


def _no_request(tmp: Path) -> Path:
    return _snapshot_like(tmp / "consult-agy-x", request=False)


@pytest.mark.parametrize("command", ["send", "discard"])
@pytest.mark.parametrize(
    "make",
    [_outside_tempdir, _wrong_prefix, _already_claimed, _symlink, _no_request],
)
def test_rejects_what_it_did_not_prepare(run, fake_agy, tmp_path, command, make):
    target = make(tmp_path.resolve())
    code, _, err = run(command, str(target))
    assert code == 2
    assert "not a prepared snapshot" in err
    assert (target / "project").is_dir()
    assert not fake_agy.called


def test_discard_prepared_consult(prepare, run, fake_agy, log):
    snapshot = prepare("consult", stdin="Check this")
    assert "Check this" in (snapshot / "prompt.txt").read_text()
    assert run("discard", str(snapshot))[0] == 0
    assert not snapshot.exists()
    assert not fake_agy.called
    assert not log.exists()


@pytest.mark.parametrize(
    ("argv", "stdin", "message"),
    [
        (["review"], "", "no changes"),
        (["review", "--base", "nope"], "", "nope"),
        (["consult"], " \n", "empty"),
        (["consult"], "x" * 100_001, "100,000"),
    ],
)
def test_bad_requests_do_not_run(run, fake_agy, log, argv, stdin, message):  # noqa: PLR0913
    code, _, err = run(*argv, stdin=stdin)
    assert code == 2
    assert message in err
    assert not fake_agy.called
    assert not log.exists()


def test_log_has_no_content(ask, fake_agy, log):
    fake_agy.answers("SECRETANSWER")
    ask("consult", stdin="SECRETQUESTION")
    (entry,) = entries(log)
    assert entry.keys() == RUN_KEYS
    assert entry["type"] == "run"
    assert entry["command"] == "consult"
    assert entry["project"] == "repo"
    assert entry["model"] == "gemini-4-neon-high"
    assert entry["agy_version"] == "9.9.9"
    assert entry["tokens"] == 1234
    assert entry["outcome"] == "answered"
    assert "SECRET" not in log.read_text()


def test_failed_run_is_logged(ask, fake_agy, log):
    fake_agy.returns(stderr="SECRETERROR", code=1)
    ask("consult", stdin="q")
    (entry,) = entries(log)
    assert entry["outcome"] == "failed"
    assert "SECRET" not in log.read_text()


def test_rate_last_wins(ask, run):
    ident = run_id(ask("consult", stdin="q")[1])
    assert run("rate", ident, "partly")[0] == 0
    assert run("rate", ident, "useful", "--note", "found a race")[0] == 0
    out = run("summary")[1]
    assert "useful: 1" in out
    assert "partly: 0" in out
    assert "found a race" in out


def test_rate_unknown_id(ask, run, log):
    ask("consult", stdin="q")
    before = log.read_bytes()
    code, _, err = run("rate", "nope", "useful")
    assert code == 2
    assert "nope" in err
    assert log.read_bytes() == before


def test_summary(ask, run, fake_agy, log):
    ident = run_id(ask("consult", stdin="q")[1])
    run("rate", ident, "useful")
    ask("consult", stdin="q")
    fake_agy.returns(code=1)
    ask("consult", stdin="q")
    lines = entries(log)
    durations = iter([10.0, 30.0, 20.0])
    for line in lines:
        if line["type"] == "run":
            line["duration"] = next(durations)
    log.write_text("".join(json.dumps(line) + "\n" for line in lines))
    code, out, _ = run("summary")
    assert code == 0
    assert "Runs: 3" in out
    assert "Rated: 1" in out
    assert "Failed: 1" in out
    assert "unrated: 1" in out
    assert "Median time: 20s" in out


def test_blank_log_line_is_skipped(ask, run, log):
    ask("consult", stdin="q")
    log.write_text(log.read_text() + "\n")
    code, out, _ = run("summary")
    assert code == 0
    assert "Runs: 1" in out


def test_summary_without_log(run):
    code, out, _ = run("summary")
    assert code == 0
    assert "No runs yet" in out


@pytest.mark.parametrize(
    "signals",
    [[signal.SIGTERM], [signal.SIGHUP], [signal.SIGTERM, signal.SIGTERM]],
    ids=["term", "hangup", "term-twice"],
)
def test_stopped_run_cleans_up(fake_agy, repo, tmp_path, signals):
    for number in range(3000):  # slow enough for a second signal mid-cleanup
        (repo / f"file{number}").touch()
    fake_agy.answers("late", delay=20)
    env = {**os.environ, "TMPDIR": str(tmp_path)}
    prepared = subprocess.run(
        [sys.executable, ca.__file__, "consult"],
        cwd=repo,
        env=env,
        input=b"q",
        capture_output=True,
        check=True,
    )
    snapshot = prepared.stdout.decode().splitlines()[-1].removeprefix("Snapshot: ")
    process = subprocess.Popen(
        [sys.executable, ca.__file__, "send", snapshot],
        cwd=repo,
        env=env,
        stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    deadline = time.monotonic() + 10
    while not fake_agy.called and time.monotonic() < deadline:
        time.sleep(0.05)
    time.sleep(0.2)
    cwd = Path(fake_agy.call["cwd"])
    assert cwd.exists()
    for number in signals:
        process.send_signal(number)
        time.sleep(0.05)
    process.wait(timeout=20)
    assert not cwd.exists()
    assert not is_running(fake_agy.call["pid"])


def test_answer_paths_point_at_repo(ask, fake_agy, repo):
    fake_agy.answers("See file://{cwd}/app.py#L1")
    out = ask("consult", stdin="q")[1]
    assert f"file://{repo}/app.py#L1" in out
