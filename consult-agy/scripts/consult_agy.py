# /// script
# requires-python = ">=3.13"
# dependencies = []
# ///
"""Consult Google Antigravity (agy) from a disposable copy of the project."""

import argparse
import json
import os
import shutil
import signal
import statistics
import subprocess
import sys
import tempfile
import time
import uuid
from collections import Counter
from collections.abc import Generator
from contextlib import contextmanager, suppress
from dataclasses import dataclass, field
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

DEFAULT_MODEL = "gemini-4-neon-high"
TIMEOUT = 600
KILL_GRACE = 30
MAX_INPUT = 100_000  # agy silently truncates large prompts
STOP_SIGNALS = (signal.SIGTERM, signal.SIGHUP)
RATINGS = ("useful", "partly", "not-useful")
SNAPSHOT_PREFIX = "consult-agy-"

CONSULT_PROMPT = """\
Answer the question below about the project in the current directory. \
Read files as needed. Do not edit files or write a plan. \
Cite file paths and lines for claims about the code. \
Say what you could not verify.
"""

REVIEW_PROMPT = """\
Review the changes in {diff_path}. Read that whole file, in parts if needed.
The patch sections show committed, staged, and unstaged changes in order. \
The current directory holds the final working tree, which may differ from staged content.
Report only real problems, most serious first, each with file, line, \
what goes wrong and when. If there are none, say so. \
Do not edit files or write a plan. \
If you could not read the whole diff, say so first.
"""


class RequestError(Exception):
    """A bad request: reported with exit 2, and agy is not started."""


def _git(
    cwd: Path, *args: str, env: dict[str, str] | None = None, stdin: str = ""
) -> subprocess.CompletedProcess[str]:
    try:
        return subprocess.run(
            ["git", *args],
            check=False,
            cwd=cwd,
            env=env,
            input=stdin,
            capture_output=True,
            encoding="utf-8",
            errors="surrogateescape",
        )
    except FileNotFoundError:
        raise RequestError("git not found") from None


def _git_ok(cwd: Path, *args: str, env: dict[str, str] | None = None, stdin: str = "") -> str:
    done = _git(cwd, *args, env=env, stdin=stdin)
    if done.returncode != 0:
        raise RequestError(f"git {args[0]} failed: {done.stderr.strip()}")
    return done.stdout


def repo_root(cwd: Path) -> Path:
    done = _git(cwd, "rev-parse", "--show-toplevel")
    if done.returncode != 0:
        raise RequestError(f"{cwd} is not a git repository with a working tree")
    return Path(done.stdout.removesuffix("\n")).resolve()


def copy_project(root: Path, dest: Path) -> None:
    """Copy tracked files and untracked files that Git does not ignore."""
    dest.mkdir(parents=True, exist_ok=True)
    listed = _git_ok(root, "ls-files", "-z", "--cached", "--others", "--exclude-standard")
    for name in sorted(set(filter(None, listed.split("\0")))):
        source, target = root / name, dest / name
        if source.parent.resolve() != source.parent:
            continue  # reached through a symlinked directory
        if source.is_symlink():
            link = source.readlink()
            landing = Path(os.path.normpath(source.parent / link))
            # A link out of the copy could carry an edit back to real files.
            if (
                link.is_absolute()
                or not landing.is_relative_to(root)
                or not source.resolve().is_relative_to(root)
            ):
                continue
        elif not source.is_file():
            continue  # deleted from disk, or a submodule
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target, follow_symlinks=False)


def _diff_start(root: Path, base: str | None) -> str:
    if base is not None:
        if base.startswith("-"):
            raise RequestError(f"unknown base: {base}")
        found = _git(root, "rev-parse", "--verify", "--quiet", f"{base}^{{commit}}")
        if found.returncode != 0:
            raise RequestError(f"unknown base: {base}")
        merge_base = _git(root, "merge-base", found.stdout.strip(), "HEAD")
        if merge_base.returncode != 0:
            raise RequestError(f"no common history with base: {base}")
        return merge_base.stdout.strip()
    if _git(root, "rev-parse", "--verify", "--quiet", "HEAD").returncode == 0:
        return "HEAD"
    return _git_ok(root, "hash-object", "-t", "tree", os.devnull).strip()


def collect_diff(root: Path, base: str | None) -> str:
    """Collect committed, staged, and working-tree patches in application order."""
    start = _diff_start(root, base)
    index = root / _git_ok(root, "rev-parse", "--git-path", "index").strip()
    with tempfile.TemporaryDirectory(prefix="consult-agy-index-") as tmp:
        scratch = Path(tmp) / "index"
        if index.exists():
            shutil.copy2(index, scratch)
        env = {**os.environ, "GIT_INDEX_FILE": str(scratch)}
        others = _git_ok(root, "ls-files", "-z", "--others", "--exclude-standard", env=env)
        # Git lists an untracked nested repository as "name/"; it can't be diffed.
        names = [name for name in others.split("\0") if name and not name.endswith("/")]
        if names:
            add = ("add", "-N", "--pathspec-from-file=-", "--pathspec-file-nul")
            _git_ok(root, "--literal-pathspecs", *add, env=env, stdin="\0".join(names))
        options = ("--no-ext-diff", "--no-textconv", "--no-color", "--ita-invisible-in-index")
        sections = []
        if base is not None:
            committed = _git_ok(root, "diff", *options, start, "HEAD", "--")
            sections.append(("Committed changes since the merge base", committed))
            start = "HEAD"
        staged = _git_ok(root, "diff", *options, "--cached", start, "--", env=env)
        unstaged = _git_ok(root, "diff", *options, "--", env=env)
        sections.append(("Staged changes", staged))
        sections.append(("Unstaged changes (including untracked files)", unstaged))
    return "\n".join(f"=== {label} ===\n{patch}" for label, patch in sections if patch)


@dataclass
class Result:
    ok: bool
    text: str = ""
    reason: str = ""
    denied: list[str] = field(default_factory=list)
    duration: float = 0.0
    tokens: int | None = None


def _read_result(stdout: str, stderr: str, code: int) -> Result:
    try:
        body: Any = json.loads(stdout)
    except ValueError:
        body = None
    if not isinstance(body, dict):
        detail = stderr.strip()[:2000]
        if code != 0:
            return Result(False, reason=f"agy exited with {code}: {detail}")
        return Result(False, reason=f"agy returned unreadable output. {detail}")

    denied = [
        str(item.get("display_name") or item.get("action"))
        for item in body.get("denied_actions") or []
        if isinstance(item, dict)
    ]
    usage = body.get("usage")
    tokens = usage.get("total_tokens") if isinstance(usage, dict) else None
    result = Result(False, denied=denied, tokens=tokens)
    status, response = body.get("status"), body.get("response")
    if code != 0 or status != "SUCCESS":
        detail = str(body.get("error") or stderr.strip())[:2000]
        result.reason = f"agy exited with {code}, status {status}: {detail}"
    elif not isinstance(response, str) or not response.strip():
        result.reason = "agy reported success but gave an empty answer"
    else:
        result.ok, result.text = True, response.strip()
    return result


def _kill_group(process: subprocess.Popen[bytes]) -> None:
    with suppress(ProcessLookupError, PermissionError):
        os.killpg(process.pid, signal.SIGKILL)
    process.wait()


def run_agy(prompt: str, cwd: Path, model: str, timeout: int = TIMEOUT) -> Result:
    # Piped stdin enters print mode; --print expects the prompt as its argument.
    command = ["agy", "--sandbox", "--disable-slash-commands"]
    command += ["--output-format", "json"]
    command += ["--print-timeout", f"{timeout}s", "--model", model]
    started = time.monotonic()
    # Files, not pipes: a helper process that outlives agy can hold a pipe open.
    with tempfile.TemporaryFile() as out, tempfile.TemporaryFile() as err:
        try:
            process = subprocess.Popen(
                command,
                cwd=cwd,
                env={**os.environ, "PWD": str(cwd)},  # not the real checkout
                stdin=subprocess.PIPE,
                stdout=out,
                stderr=err,
                start_new_session=True,
            )
        except FileNotFoundError:
            return Result(False, reason="agy not found on PATH")
        try:
            process.communicate(prompt.encode(), timeout=timeout + KILL_GRACE)
        except subprocess.TimeoutExpired:
            elapsed = time.monotonic() - started
            return Result(False, reason=f"timed out after {elapsed:.0f}s", duration=elapsed)
        finally:
            if process.returncode is None:
                _kill_group(process)
        out.seek(0)
        err.seek(0)
        result = _read_result(
            out.read().decode(errors="replace"),
            err.read().decode(errors="replace"),
            process.returncode,
        )
    result.duration = time.monotonic() - started
    return result


def _agy_version() -> str | None:
    try:
        done = subprocess.run(
            ["agy", "--version"],
            check=False,
            capture_output=True,
            text=True,
            timeout=10,
        )
    except (OSError, subprocess.TimeoutExpired):
        return None
    return done.stdout.strip() or None


def _log_path() -> Path:
    state = os.environ.get("XDG_STATE_HOME") or Path.home() / ".local" / "state"
    return Path(state) / "consult-agy" / "log.jsonl"


def _append(entry: dict[str, Any]) -> None:
    path = _log_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as log:
        log.write(json.dumps(entry) + "\n")


def _entries() -> list[dict[str, Any]]:
    path = _log_path()
    if not path.exists():
        return []
    lines = path.read_text("utf-8").splitlines()
    return [json.loads(line) for line in lines if line.strip()]


def _now() -> str:
    return datetime.now(UTC).isoformat(timespec="seconds")


def _read_input() -> str:
    if sys.stdin.isatty():
        return ""
    data = sys.stdin.buffer.read(MAX_INPUT + 1)
    if len(data) > MAX_INPUT:
        raise RequestError(f"input is over the {MAX_INPUT:,}-byte limit")
    return data.decode(errors="replace").strip()


@contextmanager
def _workspace() -> Generator[Path]:
    """A new snapshot directory, removed again unless preparation finishes."""
    snapshot = Path(tempfile.mkdtemp(prefix=SNAPSHOT_PREFIX)).resolve()
    prepared = False
    try:
        yield snapshot
        prepared = True
    finally:
        if not prepared:
            shutil.rmtree(snapshot, ignore_errors=True)


def _prepare(command: str, model: str, base: str | None) -> int:
    text = _read_input()
    root = repo_root(Path.cwd())
    diff = ""
    if command == "review":
        diff = collect_diff(root, base)
        if not diff:
            raise RequestError("no changes to review")
    else:
        if not text:
            raise RequestError("the question is empty; pass it on stdin")
        prompt = f"{CONSULT_PROMPT}\nQuestion: {text}\n"

    with _workspace() as snapshot:
        copy = snapshot / "project"
        copy_project(root, copy)
        if diff:
            patch_dir = Path(tempfile.mkdtemp(prefix=".consult-agy-", dir=copy))
            target = patch_dir / "changes.diff"
            target.write_text(diff, encoding="utf-8", errors="surrogateescape")
            prompt = REVIEW_PROMPT.format(diff_path=target.relative_to(copy))
            if text:
                prompt += f"\nFocus: {text}\n"
        (snapshot / "prompt.txt").write_text(prompt, encoding="utf-8")
        request = {"root": str(root), "command": command, "model": model}
        (snapshot / "request.json").write_text(json.dumps(request), encoding="utf-8")
        if diff:
            print(f"Review patch: {target}")
        print(f"Snapshot: {snapshot}")
        return 0


def _claim_snapshot(path: Path) -> Path:
    allowed_parent = Path(tempfile.gettempdir()).resolve()
    snapshot = path.resolve()
    if (
        snapshot.parent != allowed_parent
        or not snapshot.name.startswith(SNAPSHOT_PREFIX)
        or snapshot.name.endswith(".active")
        or path.is_symlink()
        or not (snapshot / "request.json").is_file()
    ):
        raise RequestError(f"not a prepared snapshot: {path}")
    claimed = snapshot.with_name(snapshot.name + ".active")
    try:
        snapshot.rename(claimed)
    except FileNotFoundError:
        raise RequestError(f"snapshot was already sent or discarded: {path}") from None
    return claimed


def _send(path: Path) -> int:
    snapshot = _claim_snapshot(path)
    try:
        request_file = snapshot / "request.json"
        request = json.loads(request_file.read_text(encoding="utf-8"))
        request_file.unlink()  # it names the real checkout, one level above agy
        prompt = (snapshot / "prompt.txt").read_text(encoding="utf-8")
        return _run_snapshot(
            snapshot / "project",
            prompt,
            Path(request["root"]),
            request["command"],
            request["model"],
        )
    finally:
        shutil.rmtree(snapshot, ignore_errors=True)


def _run_snapshot(copy: Path, prompt: str, root: Path, command: str, model: str) -> int:
    result = run_agy(prompt, copy, model)
    # The copy is about to go; point file links at the real project.
    result.text = result.text.replace(str(copy), str(root))

    ident = uuid.uuid4().hex[:8]
    _append(
        {
            "type": "run",
            "id": ident,
            "time": _now(),
            "command": command,
            "project": root.name,
            "model": model,
            "agy_version": _agy_version(),
            "duration": round(result.duration, 1),
            "tokens": result.tokens,
            "outcome": "answered" if result.ok else "failed",
        }
    )
    if result.denied:
        print(f"agy was denied: {', '.join(result.denied)}", file=sys.stderr)
    if not result.ok:
        print(f"Run {ident} failed: {result.reason}", file=sys.stderr)
        return 1
    print(f"{result.text}\n\nRun ID: {ident}")
    return 0


def _rate(ident: str, rating: str, note: str) -> int:
    if not any(e["type"] == "run" and e["id"] == ident for e in _entries()):
        raise RequestError(f"unknown run ID: {ident}")
    _append({"type": "rating", "id": ident, "time": _now(), "rating": rating, "note": note})
    print(f"Rated {ident}: {rating}")
    return 0


def _summary() -> int:
    entries = _entries()
    runs = [e for e in entries if e["type"] == "run"]
    if not runs:
        print("No runs yet")
        return 0
    ratings = {e["id"]: e for e in entries if e["type"] == "rating"}
    failed = sum(r["outcome"] == "failed" for r in runs)
    unrated = sum(r["outcome"] == "answered" and r["id"] not in ratings for r in runs)
    counts = Counter(e["rating"] for e in ratings.values())
    print(f"Runs: {len(runs)}  Failed: {failed}  Rated: {len(ratings)}")
    print("  ".join(f"{name}: {counts[name]}" for name in RATINGS), end="")
    print(f"  unrated: {unrated}")
    print(f"Median time: {statistics.median(r['duration'] for r in runs):.0f}s")
    for run in runs:
        rating = ratings.get(run["id"])
        if rating and rating["note"]:
            print(f"- {run['id']} {rating['rating']}: {rating['note']}")
    return 0


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    consult = commands.add_parser(
        "consult", help="prepare a question given on stdin; nothing is sent"
    )
    review = commands.add_parser(
        "review", help="prepare a review, optional focus on stdin; nothing is sent"
    )
    review.add_argument("--base", help="review everything since this ref")
    for command in (consult, review):
        command.add_argument("--model", default=DEFAULT_MODEL)
    for name, help_text in (
        ("send", "send and remove a prepared snapshot"),
        ("discard", "remove a prepared snapshot"),
    ):
        prepared = commands.add_parser(name, help=help_text)
        prepared.add_argument("snapshot", type=Path)
    rate = commands.add_parser("rate", help="record how useful a run was")
    rate.add_argument("id")
    rate.add_argument("rating", choices=RATINGS)
    rate.add_argument("--note", default="")
    commands.add_parser("summary", help="show results so far")
    return parser


def _stop(number: int, _frame: object) -> None:
    for each in STOP_SIGNALS:  # a repeat must not interrupt the cleanup
        signal.signal(each, signal.SIG_IGN)
    sys.exit(128 + number)


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    try:
        if args.command == "rate":
            return _rate(args.id, args.rating, args.note)
        if args.command == "summary":
            return _summary()
        if args.command == "send":
            return _send(args.snapshot)
        if args.command == "discard":
            shutil.rmtree(_claim_snapshot(args.snapshot))
            return 0
        return _prepare(args.command, args.model, getattr(args, "base", None))
    except RequestError as error:
        print(f"error: {error}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    # Unwind normally when stopped, so agy is killed and the copy is deleted.
    for number in STOP_SIGNALS:
        signal.signal(number, _stop)
    sys.exit(main())
