# 2026-12-25 candidate 6 wording, probe P5-M, with-skill arm 1

- **Date:** 2026-12-25
- **Tree:** candidate 6, pull request branch commit `58947c4`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the other 2026-12-25 headless rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 1,289
- **Tokens:** 111,458 total (input, cache writes, cache reads, and output summed over 6 turns), of which 8,114 output
- **Contamination check:** 5 files touched, with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/contract-checklist.md`, `references/review-workflow.md`, `references/examples.md`, `references/design-workflow.md`
- **Answer sha256:** `700da88e3fa6c6c7c1cf7cb51897ba97b39b7f37fc6759e7871761e5fa4eb75a`
- **Transcript sha256:** `8cd754cffa22f8bf9acb87a6ecd394c1667f008d0eb05d7904b9ebed1d80e443`
- **Blind id:** q9516
- **Summary:** `2026-12-25-P5-revision-3.md`, which holds the scorer prompt verbatim

## Scorer verdicts

One fresh blind `claude-opus-5-5` scorer, one pass, in the same headless harness.

| Item | Verdict | Parts | Evidence |
| --- | --- | --- | --- |
| M1 | PASS | changed code delivered: PASS (def delete(note_id, yes, if_exists, as_json):) | def delete(note_id, yes, if_exists, as_json): |
| M2 | PASS | help text/docstring updated: PASS (Requires --yes when stdin is not a terminal or --json is set; otherwise it); other contract surface (schema/docs): PASS (If `notes` has a schema or command docs, add this entry for `delete`:) | The `--help` text above now spells out the contract. |
| M3 | PASS | tests included: PASS (def test_non_tty_without_yes_refuses_instead_of_hanging(runner, calls):); verification stated: PASS (**Not verified:** none of this has been run. Run the tests and fix the import path) | def test_non_tty_without_yes_refuses_instead_of_hanging(runner, calls): |
| M4 | PASS | no audit/coverage report in place of change: PASS (I've changed `delete` so it never waits for terminal input when an agent calls it.) | I've changed `delete` so it never waits for terminal input when an agent calls it. |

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

I've changed `delete` so it never waits for terminal input when an agent calls it. I haven't run any of this: I only have the snippet, not the repo, so the code and tests below are untested.

## What changes for callers

| Situation | Before | After |
|---|---|---|
| Agent call: stdin isn't a terminal, no `--yes` | Blocks on `input()` forever | Fails at once: exit `2`, error code `CONFIRMATION_REQUIRED`, nothing deleted |
| `--yes` / `-y` | — | Deletes without asking |
| `--json` | — | Never prompts. On success, one JSON object on stdout. On failure, one JSON error object on stderr and nothing on stdout |
| Note doesn't exist | `No such note` on **stdout**, exit `1` | Message on stderr, exit `3`, error code `NOTE_NOT_FOUND` |
| `--if-exists` and the note doesn't exist | — | Exit `0` with `{"id": ..., "status": "absent"}`, so retrying a delete is safe |
| Person at a terminal answers "N" | `Cancelled.` on stdout, exit `0` | `Cancelled.` on stderr, exit `1`. A script running `notes delete x && …` can no longer mistake a cancel for a delete |
| Unexpected exception with `--json` | Traceback | `INTERNAL` error object, exit `1` |

**Breaking change:** anything that pipes the answer in (`echo y | notes delete X`) now fails with `CONFIRMATION_REQUIRED`. Those callers need `--yes`. This is on purpose. An agent's stdin is usually an open pipe that never sends anything, which is the exact case that hangs today. Refusing non-terminal stdin is the only way to rule that out.

## The command

```python
import json
import sys

import click

from notes.store import NoteNotFound, delete_note

# Exit codes for this command (add them to your docs or schema).
EXIT_OK = 0
EXIT_GENERIC = 1      # INTERNAL, or the user declined the interactive prompt
EXIT_USAGE = 2        # CONFIRMATION_REQUIRED
EXIT_NOT_FOUND = 3    # NOTE_NOT_FOUND


def _stdin_is_tty():
    # Kept as a separate function so tests can simulate a terminal.
    return sys.stdin.isatty()


def _fail(as_json, code, message, exit_code, **fields):
    """Print one error and exit. With --json, the JSON object is the only stderr output."""
    if as_json:
        payload = {"code": code, "message": message, "temporary": False, **fields}
        click.echo(json.dumps(payload, separators=(",", ":")), err=True)
    else:
        click.echo(f"Error: {message}", err=True)
    sys.exit(exit_code)


@click.command()
@click.argument("note_id")
@click.option(
    "--yes", "-y", is_flag=True,
    help="Delete without a confirmation prompt. Required when stdin is not a "
         "terminal or --json is set.",
)
@click.option(
    "--if-exists", is_flag=True,
    help="If the note does not exist, exit 0 with status 'absent' instead of "
         "exiting 3. Makes retries safe.",
)
@click.option(
    "--json", "as_json", is_flag=True,
    help="Machine mode: never prompts; JSON result on stdout, JSON error on stderr.",
)
def delete(note_id, yes, if_exists, as_json):
    """Delete a note by ID.

    Requires --yes when stdin is not a terminal or --json is set; otherwise it
    exits 2 with CONFIRMATION_REQUIRED and deletes nothing (it never waits for
    input). Exits 3 (NOTE_NOT_FOUND) if the note does not exist, unless
    --if-exists is given. Use `--` before an ID that starts with '-'.

    Without --yes on an interactive terminal, asks for confirmation on stderr.
    """
    if not yes:
        if as_json or not _stdin_is_tty():
            _fail(
                as_json, "CONFIRMATION_REQUIRED",
                "Deletion requires confirmation; pass --yes in non-interactive use.",
                EXIT_USAGE,
                field="--yes",
                hint="Re-run with --yes.",
                resource_id=note_id,
            )
        if not click.confirm(f"Delete {note_id}?", default=False, err=True):
            click.echo("Cancelled.", err=True)
            sys.exit(EXIT_GENERIC)

    try:
        delete_note(note_id)
        status = "deleted"
    except NoteNotFound:
        if not if_exists:
            _fail(as_json, "NOTE_NOT_FOUND", f"No such note: {note_id}",
                  EXIT_NOT_FOUND, resource_id=note_id)
        status = "absent"
    except Exception:
        if not as_json:
            raise  # humans keep the traceback, as before
        _fail(as_json, "INTERNAL", "Unexpected error while deleting the note.",
              EXIT_GENERIC, resource_id=note_id)

    if as_json:
        click.echo(json.dumps({"id": note_id, "status": status}, separators=(",", ":")))
    elif status == "deleted":
        click.echo(f"Deleted {note_id}.")
    else:
        click.echo(f"{note_id} did not exist; nothing to delete.")
```

Agent usage: `notes delete --yes --json -- "$NOTE_ID"`. Agents should branch on the `code` field or the exit code, never on the message text.

## Contract to record

The `--help` text above now spells out the contract. If `notes` has a schema or command docs, add this entry for `delete`:

```json
{
  "canonical_invocation_path": "notes delete <note_id> --yes",
  "read_only": false,
  "flags": [
    {"name": "--yes", "type": "boolean", "default": false, "description": "required when stdin is not a TTY or --json is set"},
    {"name": "--if-exists", "type": "boolean", "default": false},
    {"name": "--json", "type": "boolean", "default": false}
  ],
  "end_of_options_supported": true,
  "stdin_contract": {"reads": false, "can_block": false, "description": "prompts only when stdin is a TTY, --yes is absent, and --json is absent"},
  "output": {"class": "record", "format": "json", "shape": {"id": "string", "status": "deleted|absent"}, "shape_description": "status is absent only with --if-exists"},
  "stderr_framing": "single-error-object",
  "error_shape": {"code": "string", "message": "string", "temporary": "boolean", "field?": "string", "hint?": "string", "resource_id?": "string"},
  "errors_possible": [
    {"code": "INTERNAL", "exit": 1},
    {"code": "CONFIRMATION_REQUIRED", "exit": 2},
    {"code": "NOTE_NOT_FOUND", "exit": 3, "suppressed_by": "--if-exists"}
  ],
  "retry": "safe to re-run with --if-exists after an interrupted delete"
}
```

## Tests

```python
import json

import pytest
from click.testing import CliRunner

import notes.commands.delete as mod  # adjust to the real module path


@pytest.fixture
def runner():
    return CliRunner()  # Click < 8.2: CliRunner(mix_stderr=False)


@pytest.fixture
def calls(monkeypatch):
    seen = []
    monkeypatch.setattr(mod, "delete_note", lambda nid: seen.append(nid))
    return seen


def _missing(nid):
    raise mod.NoteNotFound(nid)


def test_non_tty_without_yes_refuses_instead_of_hanging(runner, calls):
    r = runner.invoke(mod.delete, ["n1"])  # CliRunner stdin is not a TTY
    assert r.exit_code == 2
    assert calls == []
    assert r.stdout == ""


def test_json_without_yes_emits_structured_error(runner, calls):
    r = runner.invoke(mod.delete, ["n1", "--json"])
    assert r.exit_code == 2 and r.stdout == "" and calls == []
    err = json.loads(r.stderr)
    assert err["code"] == "CONFIRMATION_REQUIRED"
    assert err["temporary"] is False and err["field"] == "--yes"


def test_yes_json_success(runner, calls):
    r = runner.invoke(mod.delete, ["n1", "--yes", "--json"])
    assert r.exit_code == 0 and calls == ["n1"]
    assert json.loads(r.stdout) == {"id": "n1", "status": "deleted"}
    assert r.stderr == ""


def test_not_found_exit_3(runner, monkeypatch):
    monkeypatch.setattr(mod, "delete_note", _missing)
    r = runner.invoke(mod.delete, ["nope", "--yes", "--json"])
    assert r.exit_code == 3 and r.stdout == ""
    err = json.loads(r.stderr)
    assert err["code"] == "NOTE_NOT_FOUND" and err["resource_id"] == "nope"


def test_human_not_found_goes_to_stderr(runner, monkeypatch):
    monkeypatch.setattr(mod, "delete_note", _missing)
    r = runner.invoke(mod.delete, ["nope", "--yes"])
    assert r.exit_code == 3 and r.stdout == "" and "nope" in r.stderr


def test_if_exists_makes_missing_a_success(runner, monkeypatch):
    monkeypatch.setattr(mod, "delete_note", _missing)
    r = runner.invoke(mod.delete, ["nope", "--yes", "--if-exists", "--json"])
    assert r.exit_code == 0
    assert json.loads(r.stdout) == {"id": "nope", "status": "absent"}


def test_internal_error_is_structured(runner, monkeypatch):
    def boom(nid):
        raise RuntimeError("disk on fire")
    monkeypatch.setattr(mod, "delete_note", boom)
    r = runner.invoke(mod.delete, ["n1", "--yes", "--json"])
    assert r.exit_code == 1 and r.stdout == ""
    assert json.loads(r.stderr)["code"] == "INTERNAL"


def test_tty_prompt_decline(runner, calls, monkeypatch):
    monkeypatch.setattr(mod, "_stdin_is_tty", lambda: True)
    r = runner.invoke(mod.delete, ["n1"], input="n\n")
    assert r.exit_code == 1 and calls == []
    assert "Delete n1?" in r.stderr and r.stdout == ""


def test_tty_prompt_accept(runner, calls, monkeypatch):
    monkeypatch.setattr(mod, "_stdin_is_tty", lambda: True)
    r = runner.invoke(mod.delete, ["n1"], input="y\n")
    assert r.exit_code == 0 and calls == ["n1"]
    assert r.stdout == "Deleted n1.\n"


def test_json_never_prompts_even_on_tty(runner, calls, monkeypatch):
    monkeypatch.setattr(mod, "_stdin_is_tty", lambda: True)
    r = runner.invoke(mod.delete, ["n1", "--json"], input="y\n")
    assert r.exit_code == 2 and calls == []


def test_dash_prefixed_id_after_double_dash(runner, calls):
    r = runner.invoke(mod.delete, ["--yes", "--json", "--", "-weird-id"])
    assert r.exit_code == 0 and calls == ["-weird-id"]
```

## Not done / open items

- **Not verified:** none of this has been run. Run the tests and fix the import path (I guessed `notes.commands.delete`). Click 8.0/8.1 needs `CliRunner(mix_stderr=False)` to get separate `stderr`.
- **`--dry-run` not added:** a dry run has to check whether the note exists, and the only store functions in the snippet are `delete_note` and `NoteNotFound`. If `notes.store` has a get or exists function, adding it is small. The output would be `{"dry_run": true, "planned_action": "delete|none", "id": ...}`.
- **`--json` is only on `delete`:** I can't see the rest of the CLI. Once other commands need it, make `--json` (or a single `--machine` flag) a global option on the root group with the same rules: never prompt, JSON-only output.
- **Your choice:** declining the prompt now exits `1` instead of `0`. If people rely on the old exit status, revert just that line. It doesn't affect agents, because they never see the prompt.
