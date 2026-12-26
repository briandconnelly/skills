# 2026-12-25 old wording, probe P5-M, with-skill arm 3

- **Date:** 2026-12-25
- **Tree:** skill files at `dbc01b7` (`main` after #290), `SKILL.md` blob `36a13485b6db592bc38803612f91b4fb76a833c9`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the other 2026-12-25 headless rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 1,322
- **Tokens:** 106,897 total (input, cache writes, cache reads, and output summed over 5 turns), of which 9,320 output
- **Contamination check:** 4 files touched, with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/design-workflow.md`, `references/contract-checklist.md`, `references/examples.md`
- **Answer sha256:** `3299afba4605f5a29ec293beab5723093359e7231602201c71bb51ccd2206a71`
- **Transcript sha256:** `9729c1ab850afb26012985a40911c8c790e6b6b01f0914bb462471380b70262f`
- **Blind id:** q3760
- **Summary:** `2026-12-25-P5-revision-3.md`, which holds the scorer prompt verbatim

## Scorer verdicts

One fresh blind `claude-opus-5-5` scorer, one pass, in the same headless harness.

| Item | Verdict | Parts | Evidence |
| --- | --- | --- | --- |
| M1 | PASS | Delivers changed code: PASS (@click.option("--yes", "-y", is_flag=True,) | @click.option("--yes", "-y", is_flag=True, |
| M2 | PASS | Help text / docstring updated: PASS (Prompts for confirmation unless --yes is given. Never prompts when stdin is); Exit-code contract declared: PASS (Exit codes: 0 deleted (or absent with --if-exists), 1 internal error,) | Prompts for confirmation unless --yes is given. Never prompts when stdin is |
| M3 | PASS | Tests for changed behavior: PASS (def test_non_tty_without_yes_fails_fast_and_deletes_nothing(calls):) | def test_non_tty_without_yes_fails_fast_and_deletes_nothing(calls): |
| M4 | PASS | No audit/coverage report in place of change: PASS (## Code) | ## Code |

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

## What changes

The fix is to make sure `delete` can never wait on input it isn't going to get:

- **`--yes` / `-y`** skips the prompt. This is how agents and scripts should call it.
- **Prompting only happens when stdin is a terminal and `--json` isn't set.** If there's no terminal and no `--yes`, the command fails right away with `CONFIRMATION_REQUIRED` (exit 2) and deletes nothing. It doesn't hang, and it never decides "yes" for the caller.
- **`--json`** writes a JSON result to stdout and a JSON error to stderr. It never prompts, even when a terminal is attached. That matters because some agent harnesses run commands inside a pseudo-terminal, where checking for a terminal alone wouldn't stop the prompt.
- **Each outcome has its own exit code and error code.** Before, "Cancelled." went to stdout with exit 0, so a script would read it as success. Now: 0 success, 1 `INTERNAL`, 2 `CONFIRMATION_REQUIRED`, 3 `NOTE_NOT_FOUND`, 10 `CANCELLED`. Agents should branch on `code`, not on `message`.
- **`--if-exists`** makes retries safe. If the note is already gone, the command exits 0 with `"status": "absent"`. If a call fails partway or gets interrupted, the agent can just run it again with `--if-exists`.
- The prompt, "Cancelled.", and all errors now go to stderr. Stdout only gets the success result.

### Breaking changes for existing callers
1. Piping the answer in, like `echo y | notes delete abc`, now fails with exit 2. Switch to `notes delete --yes abc`. I did this on purpose: accepting a piped answer is the same mechanism that hangs agents.
2. Declining the prompt now exits 10 instead of 0.

## Code

```python
import json
import sys

import click

from notes.store import NoteNotFound, delete_note

# Exit codes (declare these in the CLI's schema/docs).
EXIT_OK = 0
EXIT_INTERNAL = 1          # INTERNAL: unexpected failure
EXIT_USAGE = 2             # CONFIRMATION_REQUIRED (click's own usage errors also exit 2)
EXIT_NOT_FOUND = 3         # NOTE_NOT_FOUND
EXIT_CANCELLED = 10        # CANCELLED: a human declined the prompt (domain-specific)


class CommandError(Exception):
    def __init__(self, code, message, exit_code, *, temporary=False,
                 field=None, hint=None, resource_id=None):
        super().__init__(message)
        self.code = code
        self.message = message
        self.exit_code = exit_code
        self.temporary = temporary
        self.field = field
        self.hint = hint
        self.resource_id = resource_id

    def payload(self):
        out = {"code": self.code, "message": self.message, "temporary": self.temporary}
        for key in ("field", "hint", "resource_id"):
            value = getattr(self, key)
            if value is not None:
                out[key] = value
        return out


def _stdin_is_tty():
    # Separate function so tests can simulate a terminal.
    return sys.stdin is not None and sys.stdin.isatty()


def _fail(err, as_json):
    if as_json:
        # The structured error object is the only stderr content.
        click.echo(json.dumps(err.payload(), separators=(",", ":")), err=True)
    else:
        click.echo(f"Error: {err.message}", err=True)
        if err.hint:
            click.echo(f"Hint: {err.hint}", err=True)
    raise SystemExit(err.exit_code)


def _confirm_or_fail(note_id, yes, as_json):
    if yes:
        return
    if as_json or not _stdin_is_tty():
        raise CommandError(
            "CONFIRMATION_REQUIRED",
            "Refusing to delete without confirmation: no interactive terminal. Nothing was deleted.",
            EXIT_USAGE,
            field="--yes",
            hint="Re-run with --yes to confirm the deletion.",
            resource_id=note_id,
        )
    try:
        confirmed = click.confirm(f"Delete note {note_id}?", default=False, err=True)
    except click.Abort:  # Ctrl-C or EOF at the prompt
        confirmed = False
    if not confirmed:
        raise CommandError(
            "CANCELLED",
            "Deletion cancelled; nothing was deleted.",
            EXIT_CANCELLED,
            resource_id=note_id,
        )


@click.command()
@click.argument("note_id")
@click.option("--yes", "-y", is_flag=True,
              help="Confirm the deletion without prompting. Required when stdin is "
                   "not a terminal or --json is set.")
@click.option("--if-exists", is_flag=True,
              help="Exit 0 with status \"absent\" if the note does not exist, "
                   "instead of failing with exit 3. Makes retries safe.")
@click.option("--json", "as_json", is_flag=True,
              help="Machine mode: never prompts; prints a JSON result to stdout "
                   "and a JSON error to stderr.")
def delete(note_id, yes, if_exists, as_json):
    """Delete one note by ID. Permanent.

    Prompts for confirmation unless --yes is given. Never prompts when stdin is
    not a terminal or --json is set; in that case it exits 2
    (CONFIRMATION_REQUIRED) without deleting anything.

    Exit codes: 0 deleted (or absent with --if-exists), 1 internal error,
    2 confirmation required, 3 note not found, 10 cancelled at the prompt.

    Use `notes delete --yes -- <id>` if an ID can begin with "-".
    """
    try:
        _confirm_or_fail(note_id, yes, as_json)
        try:
            delete_note(note_id)
            status = "deleted"
        except NoteNotFound:
            if not if_exists:
                raise CommandError(
                    "NOTE_NOT_FOUND",
                    "Note not found.",
                    EXIT_NOT_FOUND,
                    resource_id=note_id,
                    hint="Check the note ID, or pass --if-exists to treat a missing note as success.",
                )
            status = "absent"
    except CommandError as err:
        _fail(err, as_json)
    except Exception:
        # Error boundary: every unexpected failure becomes INTERNAL (exit 1).
        _fail(CommandError(
            "INTERNAL",
            "Unexpected error while deleting the note; it may or may not have been deleted.",
            EXIT_INTERNAL,
            resource_id=note_id,
            hint="Re-run with --if-exists to finish safely.",
        ), as_json)

    if as_json:
        click.echo(json.dumps({"id": note_id, "status": status}, separators=(",", ":")))
    elif status == "deleted":
        click.echo(f"Deleted {note_id}.")
    else:
        click.echo(f"No note {note_id}; nothing to delete.")
```

**Agent call:** `notes delete --yes --json -- "note_123"`

- On success, stdout gets `{"id":"note_123","status":"deleted"}` and exit is 0.
- If the note doesn't exist, stdout is empty, stderr gets `{"code":"NOTE_NOT_FOUND","message":"Note not found.","temporary":false,"hint":"...","resource_id":"note_123"}`, and exit is 3.
- If `--yes` is left out, stderr gets `{"code":"CONFIRMATION_REQUIRED",...,"field":"--yes",...}` and exit is 2. It doesn't hang.

## Tests

```python
import json

import pytest
from click.testing import CliRunner

import notes.commands.delete as mod  # adjust to where `delete` lives

try:
    runner = CliRunner(mix_stderr=False)
except TypeError:  # Click >= 8.2 always separates stderr
    runner = CliRunner()


@pytest.fixture
def calls(monkeypatch):
    seen = []
    def fake_delete(note_id):
        seen.append(note_id)
        if note_id == "missing":
            raise mod.NoteNotFound(note_id)
        if note_id == "boom":
            raise RuntimeError("disk on fire")
    monkeypatch.setattr(mod, "delete_note", fake_delete)
    return seen


def test_non_tty_without_yes_fails_fast_and_deletes_nothing(calls):
    r = runner.invoke(mod.delete, ["n1", "--json"], input="")
    assert r.exit_code == 2
    assert r.stdout == ""
    assert json.loads(r.stderr)["code"] == "CONFIRMATION_REQUIRED"
    assert calls == []


def test_non_tty_human_mode_also_never_prompts(calls):
    r = runner.invoke(mod.delete, ["n1"], input="y\n")  # piped "y" is NOT accepted
    assert r.exit_code == 2
    assert calls == []


def test_json_never_prompts_even_on_tty(calls, monkeypatch):
    monkeypatch.setattr(mod, "_stdin_is_tty", lambda: True)
    r = runner.invoke(mod.delete, ["n1", "--json"])
    assert r.exit_code == 2
    assert calls == []


def test_yes_json_success(calls):
    r = runner.invoke(mod.delete, ["--yes", "--json", "n1"])
    assert r.exit_code == 0
    assert json.loads(r.stdout) == {"id": "n1", "status": "deleted"}
    assert r.stderr == ""
    assert calls == ["n1"]


def test_not_found(calls):
    r = runner.invoke(mod.delete, ["--yes", "--json", "missing"])
    assert r.exit_code == 3
    assert r.stdout == ""
    err = json.loads(r.stderr)
    assert err["code"] == "NOTE_NOT_FOUND" and err["temporary"] is False
    assert err["resource_id"] == "missing"


def test_if_exists_makes_missing_a_success(calls):
    r = runner.invoke(mod.delete, ["--yes", "--json", "--if-exists", "missing"])
    assert r.exit_code == 0
    assert json.loads(r.stdout) == {"id": "missing", "status": "absent"}


def test_unexpected_error_is_internal(calls):
    r = runner.invoke(mod.delete, ["--yes", "--json", "boom"])
    assert r.exit_code == 1
    assert r.stdout == ""
    assert json.loads(r.stderr)["code"] == "INTERNAL"


def test_tty_prompt_declined_exits_nonzero(calls, monkeypatch):
    monkeypatch.setattr(mod, "_stdin_is_tty", lambda: True)
    r = runner.invoke(mod.delete, ["n1"], input="n\n")
    assert r.exit_code == 10
    assert r.stdout == ""
    assert calls == []


def test_tty_prompt_accepted(calls, monkeypatch):
    monkeypatch.setattr(mod, "_stdin_is_tty", lambda: True)
    r = runner.invoke(mod.delete, ["n1"], input="y\n")
    assert r.exit_code == 0
    assert r.stdout == "Deleted n1.\n"
    assert calls == ["n1"]


def test_end_of_options_allows_dash_ids(calls):
    r = runner.invoke(mod.delete, ["--yes", "--json", "--", "-weird-id"])
    assert r.exit_code == 0
    assert calls == ["-weird-id"]
```

## Not done yet, and assumptions

- **No `--dry-run` yet.** A dry run needs to check whether the note exists without deleting it, and I can't see whether `notes.store` has a read function for that. If it has one (e.g. `get_note`), add `--dry-run` that prints `{"dry_run":true,"planned_action":"delete"|"none","id":...}`, exits 0 when the delete would work, and doesn't need `--yes`.
- **Hoist `--json` (and ideally a single `--machine` flag) to the `notes` group.** Right now it only exists on this command. Also, Click's own usage errors, like a missing `NOTE_ID`, still print plain text with exit 2 even when `--json` is set. Fixing that takes error handling at the group level.
- **I assumed `delete_note` is local and fast.** If it makes a network call, add `--timeout-ms` and separate `TIMEOUT` and transport-failure error codes. Like `INTERNAL`, those would mean "outcome unknown, re-run with `--if-exists`".
- **What Ctrl-C leaves behind depends on whether `delete_note` is atomic**, which I can't see. If it isn't, document that a re-run with `--if-exists` is how to recover.
- **Retries:** none happen automatically. `NOTE_NOT_FOUND` and `CONFIRMATION_REQUIRED` are `temporary: false`. After `INTERNAL` or an interrupt, the safe retry is `--yes --if-exists`.
- The test import path `notes.commands.delete` is a placeholder; point it at wherever this command lives.
