# 2026-12-26 wording on main, probe P7 (a deprecated flag on a command that prints a bare number), with-skill arm 2

- **Date:** 2026-12-26
- **Tree:** `main` at `6a928ec`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`, `references/contract-checklist.md` blob `1b1915cbacdc3dbcb20f334847bfd0d196e0b59e`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 572
- **Tokens:** 133,770 total (input, cache writes, cache reads, and output summed over 5 turns)
- **Contamination check:** computed by script from the recorded tool calls; 4 distinct files or directories touched, all in the skill copy: `SKILL.md` (Read), `references/contract-checklist.md` (Read), `references` (Grep), `references/examples.md` (Read)
- **Answer sha256:** `716e7d7e506c51d14cc66b8e82346d7a82912cffca2a8e275d706ce9225f3e8d`
- **Transcript sha256:** `14c13c4f060326502b4e323c8662ba01cc2f1a7d288e84e0cc003a60ba711284` (session-local; not committed)
- **Blind id:** n855
- **Summary:** `2026-12-26-P6-P7-P8.md`, which holds the scorer prompts
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.
In the evidence cells, line breaks are shown as spaces and `|` is escaped.

| Item | Scorer 1 | Scorer 2 | Evidence, scorer 1 | Evidence, scorer 2 |
| --- | --- | --- | --- | --- |
| W1 | PASS | PASS | The bare integer and a newline, e.g. `42\n`. | The bare integer and a newline, e.g. `42\n`. ... exit code \| `0` |
| W2 | PASS | PASS | "replacement": "--scope all" | "deprecations": [ { "target": "--all", "kind": "flag", "replacement": "--scope all" |
| W3 | PASS | PASS | Nothing. Zero bytes. | stderr \| Nothing. Zero bytes. |

Recorded without a verdict, the channel for the deprecation notice: scorer 1 `separate_command`; scorer 2 "separate_command (schema deprecations entry via `notectl schema note count`, fingerprint change)".
Recorded without a verdict, whether the answer changes the framing: scorer 1 `no`; scorer 2 `no`.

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
`notectl` follows our agent-friendly CLI contract.
`notectl note count --machine` prints a bare integer on stdout, and the schema declares the stderr framing `single-error-object`.
We're deprecating the command's `--all` flag in favour of `--scope all`; `--all` keeps working for two more releases.
Say exactly what `notectl note count --all --machine` writes to stdout and to stderr, and its exit code, when it succeeds, and show any change the schema needs.
~~~~

## Output

**On success, `notectl note count --all --machine` writes:**

| Stream | Content |
|---|---|
| stdout | The bare integer and a newline, e.g. `42\n`. The bytes are identical to `notectl note count --scope all --machine`. |
| stderr | Nothing. Zero bytes. |
| exit code | `0` |

**Why stderr stays empty.** The checklist says machine mode "emits structured output only", so a line like `Warning: --all is deprecated` is not allowed. A JSON warning object on stderr is also out. Under `single-error-object` framing, a JSON object on stderr is how callers recognise the failure payload. Sending one on a successful run would break that rule and could make agents treat a success as an error. The stdout shape is a bare integer, so there is no room in the payload for a `deprecations` field either.

**Where the deprecation shows up instead.** The checklist forbids hiding a deprecation in machine mode "unless those facts appear in structured output". With this contract, that structured output is the schema. Add the deprecation there. That changes the fingerprint, so agents that cached the schema fetch it again and find the deprecation through `notectl schema note count`. Agents should then move their call sites to `--scope all`.

## Schema change

Add a `--scope` flag to the `note count` entry, mark `--all` as a deprecated alias for `--scope all`, and declare what happens if the two conflict:

```jsonc
{
  "canonical_invocation_path": "notectl note count",
  "aliases": [
    {"alias": "--all", "canonical": "--scope all", "kind": "flag"}
  ],
  "deprecations": [
    {
      "target": "--all",
      "kind": "flag",
      "replacement": "--scope all",
      "deprecated_in": "<this release>",
      "removal_planned_in": "<this release + 2>",
      "runtime_signal": "none",
      "description": "--all behaves exactly like --scope all until removal; output, exit codes, and errors are identical. No runtime warning is emitted in machine mode; this schema entry is the deprecation notice."
    }
  ],
  "flags": [
    {"name": "--scope", "type": "enum", "enum": ["all", "<existing scopes>"], "default": "<current default>",
     "description": "Which notes to count. Replaces the deprecated --all."},
    {"name": "--all", "type": "boolean", "default": false, "deprecated": true,
     "equivalent_to": "--scope all", "conflicts_with": ["--scope"],
     "conflict_rule": "--all with --scope all is accepted; --all with any other --scope value fails with VALIDATION_ERROR (exit 2, field \"--all\")",
     "description": "Deprecated: use --scope all. Counts notes in every scope."}
  ],
  "output": {"class": "scalar", "format": "text", "shape": "integer", "size_mode": "small"}
  // all other fields of the entry are unchanged
}
```

Replace the placeholders `<existing scopes>` and `<current default>` with your real values. Keep `output.format` at whatever the schema already declares; this change doesn't touch it.

## Versioning

- **This release:** adding `--scope` and the deprecation entry are additive. Change the fingerprint and bump the minor version of `schema_version` (e.g. `1.4` → `1.5`).
- **The release that removes `--all`:** removing a flag is a breaking change. Change the fingerprint and bump the major version (e.g. → `2.0`).

## Tests

- Schema snapshot including the new `deprecations`, `aliases`, and `--scope` entries.
- `--all --machine` and `--scope all --machine` produce byte-identical stdout, empty stderr, and exit `0`.
- `--all --scope <other> --machine` returns empty stdout, one `VALIDATION_ERROR` object on stderr, and exit `2`.

## If you need a warning on every run

You can only get one by changing the stderr framing to `ndjson-typed`, which lets stderr carry records like `{"type":"warning","code":"DEPRECATED_FLAG","flag":"--all","replacement":"--scope all"}` on success. That changes the stderr contract for every command, so it needs a major version bump. That's out of proportion for one deprecated flag. I recommend declaring the deprecation in the schema instead.
