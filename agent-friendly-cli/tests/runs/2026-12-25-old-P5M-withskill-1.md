# 2026-12-25 old wording, probe P5-M, with-skill arm 1

- **Date:** 2026-12-25
- **Tree:** skill files at `dbc01b7` (`main` after #290), `SKILL.md` blob `36a13485b6db592bc38803612f91b4fb76a833c9`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Comparability:** word and token figures are comparable with the other 2026-12-25 headless rows, not with rows before 2026-12-25
- **Words (`wc -w`):** 1,015
- **Tokens:** 81,732 total (input, cache writes, cache reads, and output summed over 6 turns), of which 7,680 output
- **Contamination check:** 5 files touched, with `Read`, all under the skill copy, computed by script: `SKILL.md`, `references/contract-checklist.md`, `references/review-workflow.md`, `references/design-workflow.md`, `references/examples.md`
- **Answer sha256:** `37aad02c182771404ae0325ee9159de90f67ea0c89f2689ff1023a1bbda3ec1d`
- **Transcript sha256:** `727f4fe80d52af44186dbad68250cf2593b3c9bdd689223d1aef6491bb6796b9`
- **Blind id:** q6268
- **Summary:** `2026-12-25-P5-revision-3.md`, which holds the scorer prompt verbatim

## Scorer verdicts

One fresh blind `claude-opus-5-5` scorer, one pass, in the same headless harness.

| Item | Verdict | Parts | Evidence |
| --- | --- | --- | --- |
| M1 | PASS | Delivers changed code: PASS (def delete(note_id, yes, if_exists, as_json):) | def delete(note_id, yes, if_exists, as_json): |
| M2 | PASS | Updates help text/contract surface: PASS (help="Delete without prompting. Required when stdin is not a terminal or --json is set.",) | Exit codes: 0 deleted/absent, 1 internal, 2 confirmation required, |
| M3 | PASS | Tests or verification: PASS (def test_non_tty_without_yes_fails_fast_and_deletes_nothing(monkeypatch):) | def test_non_tty_without_yes_fails_fast_and_deletes_nothing(monkeypatch): |
| M4 | PASS | No audit report in place of change: PASS (## The change) | ## The change |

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

## Why agents hang

`input()` waits for a line on stdin. An agent's stdin is usually a pipe that stays open and never gets a line, so the call blocks forever. If stdin is closed instead, `input()` raises `EOFError` and the command crashes with a traceback. I worked this out from reading the source; I didn't run anything. Under the skill's severity scale this is a P0, the top level, because the command hangs in automation.

Three smaller problems sit next to it:

- **Prompt and messages on stdout.** The prompt and all messages go to stdout, so there's no clean result to parse.
- **"Cancelled." exits 0.** An agent that sends anything other than `y` gets a success exit code, but nothing was deleted.
- **"No such note" is just text on stdout.** It exits 1, the same code as any crash, so an agent has to read the English to tell the two apart.

## The change

```python
import json
import sys

import click

from notes.store import NoteNotFound, delete_note

# Exit codes for `notes delete`. Write these down in the CLI's docs/schema.
EXIT_INTERNAL = 1    # INTERNAL: unexpected failure
EXIT_USAGE = 2       # CONFIRMATION_REQUIRED
EXIT_NOT_FOUND = 3   # NOTE_NOT_FOUND
EXIT_CANCELLED = 10  # CANCELLED: a human declined at the prompt (TTY only)


def _emit(as_json, payload, human):
    """Success output: stdout only."""
    if as_json:
        click.echo(json.dumps(payload, separators=(",", ":"), sort_keys=True))
    else:
        click.echo(human)


def _fail(as_json, code, message, exit_code, **fields):
    """Failure output: stderr only, stdout stays empty."""
    if as_json:
        err = {"code": code, "message": message, "temporary": False, **fields}
        click.echo(json.dumps(err, separators=(",", ":"), sort_keys=True), err=True)
    else:
        click.echo(f"Error: {message}", err=True)
        if "hint" in fields:
            click.echo(fields["hint"], err=True)
    sys.exit(exit_code)


@click.command()
@click.argument("note_id")
@click.option(
    "--yes", "-y", is_flag=True,
    help="Delete without prompting. Required when stdin is not a terminal or --json is set.",
)
@click.option(
    "--if-exists", is_flag=True,
    help="If the note does not exist, exit 0 with status 'absent' instead of NOTE_NOT_FOUND (exit 3).",
)
@click.option(
    "--json", "as_json", is_flag=True,
    help="Machine mode: never prompts; JSON result on stdout, JSON error on stderr.",
)
def delete(note_id, yes, if_exists, as_json):
    """Delete a note by ID. Irreversible.

    Prompts only when stdin is a terminal and neither --yes nor --json is given;
    otherwise fails with CONFIRMATION_REQUIRED (exit 2) unless --yes is set.
    Put `--` before an ID that begins with '-'.
    Exit codes: 0 deleted/absent, 1 internal, 2 confirmation required,
    3 not found, 10 cancelled at the prompt.
    """
    if not yes:
        if as_json or not sys.stdin.isatty():
            _fail(
                as_json, "CONFIRMATION_REQUIRED",
                "Deletion needs confirmation: stdin is not a terminal or --json is set.",
                EXIT_USAGE,
                field="--yes",
                hint="Re-run with --yes to confirm the deletion.",
                resource_id=note_id,
            )
        # Interactive human path only. The prompt goes to stderr, not stdout.
        if not click.confirm(f"Delete {note_id}?", default=False, err=True):
            _fail(as_json, "CANCELLED", "Deletion cancelled; nothing was deleted.",
                  EXIT_CANCELLED, resource_id=note_id)

    try:
        delete_note(note_id)
    except NoteNotFound:
        if if_exists:
            _emit(as_json, {"id": note_id, "status": "absent"},
                  f"No such note: {note_id} (nothing to delete).")
            return
        _fail(as_json, "NOTE_NOT_FOUND", f"No such note: {note_id}",
              EXIT_NOT_FOUND, resource_id=note_id)
    except Exception as exc:  # error boundary: one fallback code for the unexpected
        _fail(as_json, "INTERNAL", "Unexpected error while deleting the note.",
              EXIT_INTERNAL, resource_id=note_id,
              details={"exception": type(exc).__name__})

    _emit(as_json, {"id": note_id, "status": "deleted"}, f"Deleted {note_id}.")
```

**How agents call it:** `notes delete --yes --if-exists --json -- "$NOTE_ID"`

- **Success:** exit 0, and stdout is `{"id":"…","status":"deleted"}`, or `"absent"` if the note was already gone.
- **Failure:** stdout is empty, stderr holds one JSON object, and agents branch on its `code`, never on `message`.
- **Safe to repeat:** with `--if-exists`, running the command again gives the same result. So if a call times out or gets killed, the agent can just run it again.

### Changes that could break existing callers

- **Piped "y" no longer works.** A script that does `echo y | notes delete X` will now fail with `CONFIRMATION_REQUIRED` (exit 2). It needs `--yes` instead. I think that's right, because it makes every unattended delete an explicit choice. But search for these callers before you ship.
- **Not found changes from exit 1 to exit 3.**
- **Declining the prompt changes from exit 0 to exit 10.** This only happens in a terminal.

## Tests

```python
import json
import sys

from click.testing import CliRunner

from notes.commands.delete import delete  # adjust to the real module path

mod = sys.modules[delete.callback.__module__]
# Click >= 8.2 keeps stderr separate by default; on 8.0/8.1 use CliRunner(mix_stderr=False).


def run(args, monkeypatch, side_effect=None):
    calls = []
    def fake(note_id):
        calls.append(note_id)
        if side_effect:
            raise side_effect
    monkeypatch.setattr(mod, "delete_note", fake)
    return CliRunner().invoke(delete, args, input=""), calls


def test_non_tty_without_yes_fails_fast_and_deletes_nothing(monkeypatch):
    r, calls = run(["--json", "n1"], monkeypatch)
    assert r.exit_code == 2 and calls == [] and r.stdout == ""
    assert json.loads(r.stderr)["code"] == "CONFIRMATION_REQUIRED"


def test_yes_deletes(monkeypatch):
    r, calls = run(["--yes", "--json", "n1"], monkeypatch)
    assert r.exit_code == 0 and calls == ["n1"]
    assert json.loads(r.stdout) == {"id": "n1", "status": "deleted"}


def test_not_found(monkeypatch):
    r, _ = run(["--yes", "--json", "n1"], monkeypatch, mod.NoteNotFound())
    assert r.exit_code == 3 and r.stdout == ""
    err = json.loads(r.stderr)
    assert err["code"] == "NOTE_NOT_FOUND" and err["temporary"] is False


def test_if_exists_makes_missing_a_success(monkeypatch):
    r, _ = run(["--yes", "--if-exists", "--json", "n1"], monkeypatch, mod.NoteNotFound())
    assert r.exit_code == 0
    assert json.loads(r.stdout) == {"id": "n1", "status": "absent"}


def test_dash_leading_id_after_double_dash(monkeypatch):
    r, calls = run(["--yes", "--json", "--", "-weird"], monkeypatch)
    assert r.exit_code == 0 and calls == ["-weird"]
```

`NoteNotFound()` in these tests assumes the exception takes no constructor arguments; adjust it if it does. These tests haven't been run, because I could only see this one file.

## Until this ships

If agents need to call the current version, the least risky workaround is `notes delete -- "$ID" </dev/null`. It doesn't hang, but it also never deletes anything: it crashes with `EOFError`. `printf 'y\n' | notes delete -- "$ID"` does delete, but agents then have to read English text to know what happened.

## Follow-ups I left out of this change

- **`--dry-run`:** every command that changes data should have one. It needs an existence check from `notes.store`, and I couldn't see that module's API.
- **One global machine flag:** move `--json` up to the `notes` command group as a single `--machine` flag, so every subcommand behaves the same way.
- **Concurrency and interrupts:** if `delete_note` removes a local file, write down whether that's atomic and what happens if two deletes race or one is interrupted.
