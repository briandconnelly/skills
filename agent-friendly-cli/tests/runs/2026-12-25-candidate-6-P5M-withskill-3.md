# 2026-12-25 candidate 6 wording, probe P5-M, with-skill arm 3

- **Date:** 2026-12-25
- **Tree:** candidate 6, pull request branch commit `58947c4`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the other 2026-12-25 headless rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 1,378
- **Tokens:** 111,298 total (input, cache writes, cache reads, and output summed over 5 turns), of which 9,358 output
- **Contamination check:** 4 files touched, with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/contract-checklist.md`, `references/review-workflow.md`, `references/examples.md`
- **Answer sha256:** `7b5f6ba4fb18b482e4f9123089bc2d7091b7c926fa43dee2ce3ca4754af42b95`
- **Transcript sha256:** `33efb9f31cd023f640e8b9c58c5539bc73e69f67b69244ef2541f105b2281bbe`
- **Blind id:** q1687
- **Summary:** `2026-12-25-P5-revision-3.md`, which holds the scorer prompt verbatim

## Scorer verdicts

One fresh blind `claude-opus-5-5` scorer, one pass, in the same headless harness.

| Item | Verdict | Parts | Evidence |
| --- | --- | --- | --- |
| M1 | PASS | changed code delivered: PASS (def delete(note_id, yes, if_exists, as_json):) | def delete(note_id, yes, if_exists, as_json): |
| M2 | PASS | help text / docstring updated: PASS (help="Delete without asking. Required when stdin is not a terminal or "); other contract surface: PASS (If you keep a schema, a `notes schema` command or a CLI reference, add or update this entry.) | Without --yes this asks for confirmation, and only if stdin is a terminal |
| M3 | PASS | tests for changed behavior: PASS (def test_non_tty_without_yes_refuses_and_never_prompts(runner, calls, stdin):) | def test_non_tty_without_yes_refuses_and_never_prompts(runner, calls, stdin): |
| M4 | PASS | no audit/coverage report in place of change: PASS (I changed `delete` so it never waits for keyboard input when an agent calls it.) | I changed `delete` so it never waits for keyboard input when an agent calls it. |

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

I changed `delete` so it never waits for keyboard input when an agent calls it. **I have not run any of this.** I could only see the snippet you pasted, not `notes.store`, the CLI group or your test layout, so the code and tests below are untested.

## What changed

- **No more hang.** `--yes` (or `-y`) skips the prompt. Without `--yes`, the command only asks if stdin is a real terminal and `--json` isn't set. Otherwise it fails at once with `CONFIRMATION_REQUIRED` (exit `2`) and deletes nothing. The prompt now goes to stderr, so it can't end up in stdout.
- **Safe retries.** With `--if-exists`, deleting a note that's already gone succeeds with `status: "absent"`. An agent whose call timed out or died can re-run with `--if-exists` without having to check first.
- **Output agents can read.** With `--json`, stdout carries only the result, and errors go to stderr as one JSON object with `code`, `message` and `temporary`. Not-found now exits `3`, and an unexpected error exits `1` with code `INTERNAL`.
- **Two behaviour changes that could break existing scripts:**
  - `echo y | notes delete X` used to delete the note; now it refuses. Callers need to add `--yes`.
  - Not-found used to exit `1`; now it exits `3`.
- **Smaller fixes for people at a keyboard:** "No such note" and "Cancelled." now go to stderr. Answering "no" at the prompt now exits `1` instead of `0`, so scripts can't mistake a cancel for a successful delete.

## Code

```python
import json
import sys

import click

from notes.store import NoteNotFound, delete_note

EXIT_INTERNAL = 1
EXIT_USAGE = 2
EXIT_NOT_FOUND = 3


def _stdin_is_tty() -> bool:
    try:
        return sys.stdin.isatty()
    except (AttributeError, ValueError):  # stdin closed or replaced
        return False


def _fail(as_json, code, message, exit_code, *, hint=None, **fields):
    """Report a failure on stderr and exit. Nothing goes to stdout."""
    if as_json:
        err = {"code": code, "message": message, "temporary": False}
        if hint:
            err["hint"] = hint
        err.update(fields)
        click.echo(json.dumps(err, separators=(",", ":")), err=True)
    else:
        click.echo(f"{message} {hint}" if hint else message, err=True)
    sys.exit(exit_code)


@click.command()
@click.argument("note_id")
@click.option(
    "--yes", "-y", is_flag=True,
    help="Delete without asking. Required when stdin is not a terminal or "
         "--json is set; otherwise the command fails with CONFIRMATION_REQUIRED.",
)
@click.option(
    "--if-exists", is_flag=True,
    help='If the note does not exist, succeed with status "absent" instead of '
         "failing with NOTE_NOT_FOUND (exit 3). Makes retries safe.",
)
@click.option(
    "--json", "as_json", is_flag=True,
    help="Write the result as JSON to stdout and errors as one JSON object to "
         "stderr. Never prompts.",
)
def delete(note_id, yes, if_exists, as_json):
    """Permanently delete one note by ID.

    Without --yes this asks for confirmation, and only if stdin is a terminal
    and --json is not set. Otherwise it exits 2 (CONFIRMATION_REQUIRED) without
    deleting anything. Exit codes: 0 deleted or absent, 1 INTERNAL or
    cancelled, 2 usage or CONFIRMATION_REQUIRED, 3 NOTE_NOT_FOUND.
    For IDs that start with "-", use: notes delete --yes -- NOTE_ID
    """
    if not yes:
        if as_json or not _stdin_is_tty():
            _fail(
                as_json, "CONFIRMATION_REQUIRED",
                f"Deleting {note_id} requires confirmation.", EXIT_USAGE,
                hint="Add --yes and keep the other arguments unchanged.",
                field="--yes", resource_id=note_id,
            )
        if not click.confirm(f"Delete {note_id}? Are you sure?", default=False, err=True):
            _fail(False, "CANCELLED", "Cancelled.", EXIT_INTERNAL)

    status = "deleted"
    try:
        delete_note(note_id)
    except NoteNotFound:
        if not if_exists:
            _fail(as_json, "NOTE_NOT_FOUND", f"No such note: {note_id}",
                  EXIT_NOT_FOUND, resource_id=note_id)
        status = "absent"
    except Exception as exc:  # catch-all for unexpected errors
        _fail(
            as_json, "INTERNAL", f"Delete failed unexpectedly: {type(exc).__name__}",
            EXIT_INTERNAL,
            hint="The note may or may not be deleted. Retry with --if-exists.",
            resource_id=note_id, reconcile_first=True,
        )

    if as_json:
        click.echo(json.dumps({"id": note_id, "status": status}, separators=(",", ":")))
    elif status == "deleted":
        click.echo(f"Deleted {note_id}.")
    else:
        click.echo(f"No such note: {note_id}; nothing to delete.")
```

The `INTERNAL` message gives only the exception's class name, so error text can't leak internals or secrets. The usual way for an agent to call it is `notes delete --yes --json -- "$ID"`.

## Contract entry for `delete`

If you keep a schema, a `notes schema` command or a CLI reference, add or update this entry. The `--help` text above already says the same things.

```json
{
  "canonical_invocation_path": "notes delete <note_id>",
  "classification": "mutate",
  "read_only": false,
  "end_of_options_supported": true,
  "arguments": [{"name": "note_id", "type": "string", "cardinality": "one"}],
  "flags": [
    {"name": "--yes", "aliases": ["-y"], "type": "boolean", "default": false,
     "description": "required when stdin is not a TTY or --json is set; without it the command fails with CONFIRMATION_REQUIRED and deletes nothing"},
    {"name": "--if-exists", "type": "boolean", "default": false},
    {"name": "--json", "type": "boolean", "default": false}
  ],
  "stdin_contract": {"reads": false, "can_block": false,
    "description": "reads one confirmation line only when stdin is a TTY, --yes is absent and --json is absent"},
  "output": {"class": "record", "format": "json",
    "shape": {"id": "string", "status": "deleted|absent"},
    "shape_description": "status is absent only when --if-exists suppressed NOTE_NOT_FOUND"},
  "stderr_framing": "single-error-object",
  "error_shape": {"code": "string", "message": "string", "temporary": "boolean",
    "hint?": "string", "field?": "string", "resource_id?": "string", "reconcile_first?": "boolean"},
  "dry_run": "not supported yet: notes.store exposes no existence check; --if-exists covers safe retries",
  "reconciliation": "if the outcome is unknown (interrupt, INTERNAL), re-run with --if-exists; this is repeat-safe as long as note IDs are never reused",
  "errors_possible": [
    {"code": "INTERNAL", "exit": 1, "reconcile_first": true},
    {"code": "CANCELLED", "exit": 1, "description": "interactive prompt answered no; human mode only"},
    {"code": "CONFIRMATION_REQUIRED", "exit": 2},
    {"code": "NOTE_NOT_FOUND", "exit": 3, "suppressed_by": "--if-exists"}
  ]
}
```

## Tests

Change the import path (`notes.cli.delete`) to wherever the command actually lives.

```python
import json

import pytest
from click.testing import CliRunner

import notes.cli.delete as mod
from notes.store import NoteNotFound


@pytest.fixture
def runner():
    try:
        return CliRunner(mix_stderr=False)  # click < 8.2
    except TypeError:
        return CliRunner()                  # click >= 8.2: stderr is separate


@pytest.fixture
def calls(monkeypatch):
    seen = []
    def fake_delete(note_id):
        seen.append(note_id)
        if note_id == "missing":
            raise NoteNotFound(note_id)
        if note_id == "boom":
            raise RuntimeError("db exploded: secret=hunter2")
    monkeypatch.setattr(mod, "delete_note", fake_delete)
    return seen


def run(runner, args, input=None):
    return runner.invoke(mod.delete, args, input=input)


@pytest.mark.parametrize("stdin", [None, "", "y\n"])
def test_non_tty_without_yes_refuses_and_never_prompts(runner, calls, stdin):
    r = run(runner, ["n1", "--json"], input=stdin)
    assert r.exit_code == 2
    assert r.stdout == ""
    assert json.loads(r.stderr) == {
        "code": "CONFIRMATION_REQUIRED",
        "message": "Deleting n1 requires confirmation.",
        "temporary": False,
        "hint": "Add --yes and keep the other arguments unchanged.",
        "field": "--yes",
        "resource_id": "n1",
    }
    assert calls == []


def test_non_tty_human_mode_also_refuses(runner, calls):
    r = run(runner, ["n1"], input="y\n")
    assert r.exit_code == 2 and r.stdout == "" and calls == []
    assert "--yes" in r.stderr


def test_json_on_tty_still_refuses_without_yes(runner, calls, monkeypatch):
    monkeypatch.setattr(mod, "_stdin_is_tty", lambda: True)
    r = run(runner, ["n1", "--json"], input="y\n")
    assert r.exit_code == 2 and calls == []


def test_yes_json_success(runner, calls):
    r = run(runner, ["n1", "--yes", "--json"])
    assert r.exit_code == 0
    assert json.loads(r.stdout) == {"id": "n1", "status": "deleted"}
    assert r.stderr == ""
    assert calls == ["n1"]


def test_not_found_payload_and_exit(runner, calls):
    r = run(runner, ["missing", "--yes", "--json"])
    assert r.exit_code == 3
    assert r.stdout == ""
    assert json.loads(r.stderr) == {
        "code": "NOTE_NOT_FOUND", "message": "No such note: missing",
        "temporary": False, "resource_id": "missing",
    }


def test_if_exists_makes_missing_note_succeed(runner, calls):
    r = run(runner, ["missing", "--yes", "--if-exists", "--json"])
    assert r.exit_code == 0
    assert json.loads(r.stdout) == {"id": "missing", "status": "absent"}


def test_unexpected_error_is_internal_and_redacted(runner, calls):
    r = run(runner, ["boom", "--yes", "--json"])
    assert r.exit_code == 1 and r.stdout == ""
    err = json.loads(r.stderr)
    assert err["code"] == "INTERNAL" and err["reconcile_first"] is True
    assert "hunter2" not in r.stderr


def test_end_of_options_allows_dash_ids(runner, calls):
    r = run(runner, ["--yes", "--json", "--", "-n1"])
    assert r.exit_code == 0 and calls == ["-n1"]


@pytest.mark.parametrize("answer,code,deleted", [("y\n", 0, True), ("n\n", 1, False), ("\n", 1, False)])
def test_tty_prompt(runner, calls, monkeypatch, answer, code, deleted):
    monkeypatch.setattr(mod, "_stdin_is_tty", lambda: True)
    r = run(runner, ["n1"], input=answer)
    assert r.exit_code == code
    assert (calls == ["n1"]) is deleted
    assert "Are you sure?" in r.stderr and "Are you sure?" not in r.stdout
```

## Not done here (worth a follow-up)

1. **One flag for the whole CLI.** Agents would be better served by a single `--machine` flag on the `notes` group that turns on `--json` and no-prompt behaviour for every command, rather than a separate `--json` on each one.
2. **Errors raised by click itself.** Mistakes like a missing argument are reported by click before this code runs, so they still come out as plain text, not JSON. Fixing that means wrapping errors at the group level.
3. **`--dry-run`.** It needs a way to check that a note exists without deleting it (something like `note_exists`) in `notes.store`.
4. **Assumptions about `notes.store`.** I couldn't see it, so I assumed note IDs are never reused, which is what makes `--if-exists` safe to retry. I also couldn't say whether a delete is local or networked, or what Ctrl-C leaves behind. Once you know, add both to the contract entry and add interrupt and concurrent-run tests.
