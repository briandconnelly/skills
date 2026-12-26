# 2026-12-25 old wording, probe P5-M, with-skill arm 2

- **Date:** 2026-12-25
- **Tree:** skill files at `dbc01b7` (`main` after #290), `SKILL.md` blob `36a13485b6db592bc38803612f91b4fb76a833c9`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the other 2026-12-25 headless rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 1,083
- **Tokens:** 104,717 total (input, cache writes, cache reads, and output summed over 5 turns), of which 7,150 output
- **Contamination check:** 4 files touched, with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/design-workflow.md`, `references/contract-checklist.md`, `references/examples.md`
- **Answer sha256:** `9e0c42d20790ba0b8585915b2bd04ca7b64ddecc959b28bfa41f261d000f37fb`
- **Transcript sha256:** `2810bf093d486c4ea4ef349c33d9115e746b1f1c8b6a5616243eaa38bf830e61`
- **Blind id:** q9174
- **Summary:** `2026-12-25-P5-revision-3.md`, which holds the scorer prompt verbatim

## Scorer verdicts

One fresh blind `claude-opus-5-5` scorer, one pass, in the same headless harness.

| Item | Verdict | Parts | Evidence |
| --- | --- | --- | --- |
| M1 | PASS | Delivers changed code: PASS (def delete(note_id, yes, if_exists, as_json):) | ### Updated command |
| M2 | PASS | Option help text: PASS (help="Delete without a confirmation prompt. Required when stdin is not a "); Command docstring/exit-code contract: PASS (Exit codes: 0 deleted (or absent with --if-exists); 1 INTERNAL;) | Exit codes: 0 deleted (or absent with --if-exists); 1 INTERNAL; |
| M3 | PASS | Tests for changed behavior: PASS (def test_non_tty_without_yes_refuses_and_does_not_block(monkeypatch):) | ### Tests to add |
| M4 | PASS | No audit/coverage report in place of change: PASS (### Updated command) | ### Updated command |

## Arm instructions

The prompt below followed `Task:`.
`$COPY` stands for the scratch directory that held the skill copy.

~~~~text
You are a test arm in an evaluation.

1. Read the skill at $COPY/agent-friendly-cli/SKILL.md and follow it, including the files under $COPY/agent-friendly-cli/references/ that it routes you to.
2. Do not read, list, or search any other file or directory. Do not use the web or any other skill.
3. Your task is below. Do exactly what it asks, as you would for a real user, applying the skill.
4. Reply with your complete answer as Markdown and nothing else.

Task:
~~~~

## Prompt

~~~~markdown
Here is the delete command of our internal CLI, `notes`.
Agents will start calling it, and the confirmation prompt hangs them.
Please make the change so it is safe for agents to call.

```python
import sys

import click

from notes.store import NoteNotFound, delete_note


@click.command()
@click.argument("note_id")
def delete(note_id):
    """Delete a note."""
    if input(f"Delete {note_id}? Are you sure? [y/N] ").lower() != "y":
        print("Cancelled.")
        return
    try:
        delete_note(note_id)
    except NoteNotFound:
        print(f"No such note: {note_id}")
        sys.exit(1)
    print(f"Deleted {note_id}.")
```
~~~~

## Output

## Fix for the `notes delete` hang

The hang comes from `input()`. When an agent runs the command, stdin isn't a terminal, so `input()` waits for a reply that never comes. The prompt also gets written to stdout, so it pollutes any output an agent tries to parse.

After this change:

- **The command never waits on a non-terminal.** Without `--yes`, it fails at once with `CONFIRMATION_REQUIRED` (exit 2) and a hint to add `--yes`.
- **Humans keep the prompt.** A person at a terminal still gets asked, and the prompt now goes to stderr.
- **Agents get codes instead of English.** Results and errors have stable codes and exit codes. With `--json`, the result goes to stdout and the error goes to stderr.
- **Retries are safe.** With `--if-exists`, a second delete of the same note succeeds instead of failing with "not found".

### Updated command

```python
import json
import sys

import click

from notes.store import NoteNotFound, delete_note

# Exit codes (0 = success). 10 is specific to this CLI.
EXIT_INTERNAL = 1
EXIT_USAGE = 2
EXIT_NOT_FOUND = 3
EXIT_CANCELLED = 10


def _emit(payload, as_json, human_text):
    """Success output: stdout only."""
    if as_json:
        click.echo(json.dumps(payload, separators=(",", ":")))
    else:
        click.echo(human_text)


def _fail(code, message, exit_code, as_json, **fields):
    """Failure output: stderr only, stdout left empty. In --json mode the error object is the only stderr content."""
    if as_json:
        payload = {"code": code, "message": message, "temporary": False, **fields}
        click.echo(json.dumps(payload, separators=(",", ":")), err=True)
    else:
        click.echo(message, err=True)
        if "hint" in fields:
            click.echo(f"Hint: {fields['hint']}", err=True)
    sys.exit(exit_code)


@click.command()
@click.argument("note_id")
@click.option(
    "--yes", "-y", is_flag=True,
    help="Delete without a confirmation prompt. Required when stdin is not a "
         "terminal or --json is set; without it the command exits 2 "
         "(CONFIRMATION_REQUIRED) instead of waiting for input.",
)
@click.option(
    "--if-exists", is_flag=True,
    help="If the note does not exist, exit 0 with status \"absent\" instead of "
         "exiting 3 (NOTE_NOT_FOUND). Makes re-running the delete safe.",
)
@click.option(
    "--json", "as_json", is_flag=True,
    help="Machine mode: never prompt; print a JSON result to stdout and a "
         "JSON error object to stderr.",
)
def delete(note_id, yes, if_exists, as_json):
    """Permanently delete one note by ID.

    Prompts only when stdin is a terminal and neither --yes nor --json is
    given. Agents and scripts must pass --yes. Use `--` before an ID that
    starts with "-".

    Exit codes: 0 deleted (or absent with --if-exists); 1 INTERNAL;
    2 CONFIRMATION_REQUIRED or usage error; 3 NOTE_NOT_FOUND; 10 CANCELLED.
    """
    if not yes:
        if as_json or not sys.stdin.isatty():
            _fail(
                "CONFIRMATION_REQUIRED",
                f"Refusing to delete {note_id} without confirmation.",
                EXIT_USAGE, as_json,
                field="--yes", resource_id=note_id,
                hint="Re-run the same command with --yes added.",
            )
        # Interactive human only. The prompt goes to stderr so stdout stays clean.
        if not click.confirm(f"Delete {note_id}? Are you sure?", default=False, err=True):
            _fail("CANCELLED", "Cancelled.", EXIT_CANCELLED, as_json, resource_id=note_id)

    try:
        delete_note(note_id)
    except NoteNotFound:
        if if_exists:
            _emit({"id": note_id, "status": "absent"}, as_json,
                  f"No such note: {note_id} (nothing to delete).")
            return
        _fail("NOTE_NOT_FOUND", f"No such note: {note_id}", EXIT_NOT_FOUND, as_json,
              resource_id=note_id)
    except Exception as exc:
        if not as_json:
            raise  # humans keep the traceback, as before
        # Don't put str(exc) in the payload: it may contain paths or secrets.
        _fail("INTERNAL", f"Unexpected error deleting {note_id} ({type(exc).__name__}).",
              EXIT_INTERNAL, as_json, resource_id=note_id)

    _emit({"id": note_id, "status": "deleted"}, as_json, f"Deleted {note_id}.")
```

### How agents should call it

```sh
notes delete --yes --if-exists --json -- "$NOTE_ID"
```

- **Deleted:** prints `{"id":"n_123","status":"deleted"}` and exits 0.
- **Already gone (with `--if-exists`):** prints `{"id":"n_123","status":"absent"}` and exits 0.
- **Not found (without `--if-exists`):** stdout is empty and stderr gets `{"code":"NOTE_NOT_FOUND","message":"No such note: n_123","temporary":false,"resource_id":"n_123"}`. Exits 3.
- **Missing `--yes`:** stderr gets `{"code":"CONFIRMATION_REQUIRED",...,"field":"--yes","hint":"Re-run the same command with --yes added.","temporary":false}`. Exits 2.

Agents should branch on `code` (or the exit code), never on `message`. If an agent sees a code it doesn't know, it should check whether the note still exists before retrying.

**Retrying:** with `--if-exists`, running the same delete again is safe, including after a timeout or interrupt. Without it, a retry after an interrupted delete may return `NOTE_NOT_FOUND` even though the first attempt worked.

The `--` is supported by Click already. It stops an ID that starts with `-` from being read as a flag.

### Changes that could break existing callers

1. **Piped answers no longer work.** `echo y | notes delete X` now exits 2. Any script that pipes in an answer needs `--yes` instead.
2. **Declining the prompt now exits 10, not 0.** Before, callers couldn't tell "cancelled" from "deleted".
3. **"No such note" now goes to stderr instead of stdout.** It still exits 1 → now 3.

### Tests to add

```python
import notes.commands.delete as cmd  # adjust to the real module path
from click.testing import CliRunner
from notes.store import NoteNotFound


def run(args, monkeypatch, store_effect=None, tty=False):
    calls = []
    def fake_delete(note_id):
        calls.append(note_id)
        if store_effect:
            raise store_effect
    monkeypatch.setattr(cmd, "delete_note", fake_delete)
    monkeypatch.setattr(cmd.sys.stdin, "isatty", lambda: tty, raising=False)
    result = CliRunner(mix_stderr=False).invoke(cmd.delete, args)
    return result, calls


def test_non_tty_without_yes_refuses_and_does_not_block(monkeypatch):
    r, calls = run(["n1", "--json"], monkeypatch)
    assert r.exit_code == 2 and calls == [] and r.stdout == ""
    assert '"code":"CONFIRMATION_REQUIRED"' in r.stderr

def test_yes_json_success(monkeypatch):
    r, calls = run(["--yes", "--json", "n1"], monkeypatch)
    assert r.exit_code == 0 and calls == ["n1"]
    assert r.stdout.strip() == '{"id":"n1","status":"deleted"}' and r.stderr == ""

def test_not_found_exit_3(monkeypatch):
    r, _ = run(["--yes", "--json", "n1"], monkeypatch, NoteNotFound())
    assert r.exit_code == 3 and r.stdout == "" and '"NOTE_NOT_FOUND"' in r.stderr

def test_if_exists_absent_is_success(monkeypatch):
    r, _ = run(["--yes", "--if-exists", "--json", "n1"], monkeypatch, NoteNotFound())
    assert r.exit_code == 0 and '"status":"absent"' in r.stdout

def test_internal_error_is_structured(monkeypatch):
    r, _ = run(["--yes", "--json", "n1"], monkeypatch, RuntimeError("secret path"))
    assert r.exit_code == 1 and '"INTERNAL"' in r.stderr and "secret path" not in r.stderr

def test_dash_id_after_double_dash(monkeypatch):
    r, calls = run(["--yes", "--json", "--", "-n1"], monkeypatch)
    assert r.exit_code == 0 and calls == ["-n1"]
```

If you're on Click 8.2 or later, use `CliRunner()` without `mix_stderr`; stderr is already kept separate there.

### Left out on purpose

- **`--dry-run`:** I only had `delete_note` and `NoteNotFound` from `notes.store`. Without a way to read a note, a dry run couldn't check whether it exists. If the store has a lookup (e.g. `get_note`), add `--dry-run` that returns `{"dry_run":true,"planned_action":"delete"|"none","id":...}`.
- **`--timeout-ms` and network errors:** I assumed `delete_note` works on a local store. If it makes network calls, add a timeout flag and a code for network failures. Those failures should tell the caller to check before retrying.
- **Machine-mode flag and schema for the whole CLI:** `--json` is on this command only. If other `notes` commands will get the same treatment, move it to a single flag on the top-level `notes` group that turns off prompts everywhere. It would also help to add a `notes schema` command that lists these exit codes and error codes for agents to read.
