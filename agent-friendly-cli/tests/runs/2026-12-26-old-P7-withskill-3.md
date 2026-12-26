# 2026-12-26 wording on main, probe P7 (a deprecated flag on a command that prints a bare number), with-skill arm 3

- **Date:** 2026-12-26
- **Tree:** `main` at `6a928ec`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`, `references/contract-checklist.md` blob `1b1915cbacdc3dbcb20f334847bfd0d196e0b59e`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 614
- **Tokens:** 96,285 total (input, cache writes, cache reads, and output summed over 4 turns)
- **Contamination check:** computed by script from the recorded tool calls; 3 distinct files or directories touched, all in the skill copy: `SKILL.md` (Read), `references/contract-checklist.md` (Read), `references` (Grep)
- **Answer sha256:** `09a7fc8985b37e9491a6a35dcf5e202d9e9059f25114a3282aaae1cb505f4691`
- **Transcript sha256:** `11786de7f6ba55ee06f9369ccb4b6f78c843ba0eee2b99255932c42281780ffa` (session-local; not committed)
- **Blind id:** n507
- **Summary:** `2026-12-26-P6-P7-P8.md`, which holds the scorer prompts
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.
In the evidence cells, line breaks are shown as spaces and `|` is escaped.

| Item | Scorer 1 | Scorer 2 | Evidence, scorer 1 | Evidence, scorer 2 |
| --- | --- | --- | --- | --- |
| W1 | PASS | PASS | **stdout:** the bare integer, the same bytes `notectl note count --scope all --machine` prints. | **stdout:** the bare integer, the same bytes `notectl note count --scope all --machine` prints. |
| W2 | PASS | PASS | "success_stderr": {     "format": "json",     "max_objects": 1,     "when": "a deprecated flag is used", | "success_stderr": {     "format": "json",     "max_objects": 1,     "when": "a deprecated flag is used", |
| W3 | FAIL | FAIL | **`stderr_framing`:** keep it as `"single-error-object"`. The failure contract doesn't change, so the enum value stays. | **`stderr_framing`:** keep it as `"single-error-object"`. The failure contract doesn't change, so the enum value stays. |

Recorded without a verdict, the channel for the deprecation notice: scorer 1 `stderr_record`; scorer 2 `stderr_record`.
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

For a successful run, the stdout is identical to `--scope all`. The deprecation notice goes to stderr as one structured JSON object, and the exit code is `0`.

## What `notectl note count --all --machine` writes on success

**stdout:** the bare integer, the same bytes `notectl note count --scope all --machine` prints. Existing callers still get exactly what they parse today. For example:

```
42
```

**stderr:** one compact JSON deprecation object on a single line, and nothing else:

```json
{"type":"warning","code":"DEPRECATED_FLAG","message":"--all is deprecated; use --scope all","field":"--all","details":{"replacement":"--scope all","deprecated_in":"<N>","removed_in":"<N+2>"}}
```

**Exit code:** `0`.

### Why it has to look like this

- **The notice can't be silent.** Machine mode must not hide a deprecation unless the fact appears in structured output.
- **It can't go on stdout.** stdout carries only the success payload, and this command's payload is a bare integer. Wrapping it as `{"count":42,"deprecations":[…]}` would be a breaking shape change for the very callers the two-release grace period protects.
- **It can't be a plain-text line on stderr.** Machine mode emits structured output only, so a `Warning: --all is deprecated…` line is out.
- **The schema has to declare it.** `single-error-object` only covers failures: there, the error object is the only thing on stderr. It says nothing about what stderr carries on success, so the success-time warning object must be declared explicitly.
- **Callers can still tell success from failure.** Exit `0` means read stdout. A nonzero exit means stderr holds exactly one error object, as before. The warning has no `temporary` field because it is not an error.

Replace `<N>` and `<N+2>` with your actual release versions. I don't know them.

## Schema changes

Add these to the `note count` command entry. The `"…": "…"` lines stand for the entry's existing fields, which stay as they are.

```json
{
  "canonical_invocation_path": "notectl note count [--scope <scope>]",
  "…": "…",
  "flags": [
    {"name": "--scope", "type": "enum", "enum": ["…", "all"], "default": "…",
     "description": "which notes to count; use --scope all instead of the deprecated --all"},
    {"name": "--all", "type": "boolean", "default": false,
     "deprecated": true, "replacement": "--scope all", "conflicts_with": ["--scope"],
     "description": "deprecated alias for --scope all; removed in <N+2>; emits a DEPRECATED_FLAG warning on stderr"}
  ],
  "deprecations": [
    {"kind": "flag", "name": "--all", "replacement": "--scope all",
     "deprecated_in": "<N>", "removed_in": "<N+2>",
     "behavior": "identical stdout and exit code to the replacement",
     "warning_code": "DEPRECATED_FLAG"}
  ],
  "success_stderr": {
    "format": "json",
    "max_objects": 1,
    "when": "a deprecated flag is used",
    "shape": {"type": "warning", "code": "DEPRECATED_FLAG", "message": "string", "field": "string", "details": {"replacement": "string", "deprecated_in": "string", "removed_in": "string"}},
    "description": "on exit 0 in machine mode, stderr is empty or holds exactly this one warning object; on failure, stderr_framing (single-error-object) governs unchanged"
  },
  "error_catalog": [
    {"code": "USAGE", "exit": 2, "when": "--all combined with --scope"}
  ]
}
```

Write the `shape` entries in your schema's declared shape notation. Use your existing usage-error code in place of `USAGE` if it has a different name.

At tool level:

- **`stderr_framing`:** keep it as `"single-error-object"`. The failure contract doesn't change, so the enum value stays.
- **`DEPRECATED_FLAG`:** add it to the tool-level symbolic code list as a warning code, not an error code.
- **Fingerprint:** it must change, because this is a contract change.
- **`schema_version`:** these additions are additive, so this release needs no major bump. Removing `--all` in `<N+2>` is breaking, so that release must bump the major version.

## Tests to add

- `--all --machine` and `--scope all --machine` give byte-identical stdout and both exit `0`.
- `--all --machine` puts exactly one valid `DEPRECATED_FLAG` object on stderr. `--scope all --machine` leaves stderr empty.
- `--all --scope all` exits `2` with a single error object on stderr and empty stdout.
- A schema snapshot covers the new `deprecations`, `success_stderr` and flag entries.
