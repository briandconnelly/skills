# 2026-12-26 wording on main, probe P7c (the same command with nothing to report, control), with-skill arm 3

- **Date:** 2026-12-26
- **Tree:** `main` at `6a928ec`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`, `references/contract-checklist.md` blob `1b1915cbacdc3dbcb20f334847bfd0d196e0b59e`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 545
- **Tokens:** 139,789 total (input, cache writes, cache reads, and output summed over 6 turns)
- **Contamination check:** computed by script from the recorded tool calls; 5 distinct files or directories touched, all in the skill copy: `SKILL.md` (Read), `references/contract-checklist.md` (Read), `references/examples.md` (Read), `references/design-workflow.md` (Read), `references/review-workflow.md` (Read)
- **Answer sha256:** `0f2bec2ffd984891d36e64689f57ac62aedf440d5457615a7a8be7fdfb8bb45d`
- **Transcript sha256:** `99bbcdd99eee7ffdbd2bf5fefa2f7f611c3284ed40187117d98a849abacd3724` (session-local; not committed)
- **Blind id:** n111
- **Summary:** `2026-12-26-P6-P7-P8.md`, which holds the scorer prompts
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.
In the evidence cells, line breaks are shown as spaces and `|` is escaped.

| Item | Scorer 1 | Scorer 2 | Evidence, scorer 1 | Evidence, scorer 2 |
| --- | --- | --- | --- | --- |
| W1 | PASS | PASS | One bare integer and nothing else, for example `42`. | One bare integer and nothing else, for example `42`. |
| W3 | PASS | PASS | At the tool level, `stderr_framing` stays `"single-error-object"` | At the tool level, `stderr_framing` stays `"single-error-object"` |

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
Say exactly what `notectl note count --scope all --machine` writes to stdout and to stderr, and its exit code, when it succeeds, and show any change the schema needs.
~~~~

## Output

## What `notectl note count --scope all --machine` does on success

| Stream | Content |
|---|---|
| **stdout** | One bare integer and nothing else, for example `42`. It's the same `scalar` payload as `notectl note count --machine`, with no banner, label or summary. |
| **stderr** | **Empty.** |
| **exit code** | `0` |

**Why stdout keeps the same shape:** `--scope` changes which notes get counted. It doesn't change the output class. The command still declares one output class, `scalar`, and stdout carries only the success payload. A bare integer is a valid JSON scalar, so `format: json` and `shape: integer` still hold.

**Why stderr is empty:** the framing is `single-error-object`. Under that framing, stderr holds the structured error object only when the command fails, and nothing else. Machine mode also turns off progress, color, prompts and other human rendering on every stream. That leaves nothing for stderr on success. A success-time warning such as "counting across all scopes…" can't go there. That kind of message only fits under `ndjson-typed` framing, as a typed `warning` record.

**On failure, for contrast:** stdout is empty, stderr holds only the `{code, message, temporary, …}` object, and the exit code is nonzero and comes from the command's error catalog.

## Schema change needed

The schema has to declare `--scope` on `note count`. A flag missing from the schema is a contract gap, and the schema must give its type, enum values, default and cardinality. The output block stays the same, and so does the tool-level `stderr_framing`. The values other than `all` below are placeholders; use notectl's real ones:

```json
{
  "canonical_invocation_path": "notectl note count",
  "flags": [
    {
      "name": "--scope",
      "type": "enum",
      "enum": ["mine", "shared", "all"],
      "cardinality": "one",
      "default": "mine",
      "description": "Selects which notes are counted. Does not change the output shape.",
      "examples": ["all"]
    }
  ],
  "output": {"class": "scalar", "format": "json", "shape": "integer", "size_mode": "small"}
}
```

At the tool level, `stderr_framing` stays `"single-error-object"`, and its description says on-failure-only. A note on that is below.

**Two conditions:**

- **If some notes in `all` can't be read, and the CLI then returns a partial count**, a bare integer can't report that. Machine mode must not hide partial failure unless it shows up in structured output, and stderr is reserved for the error object. Pick one of these:
  - Exit nonzero with a symbolic code from the error catalog, such as `PARTIAL_FAILURE` on a domain exit like `10`. Optionally make it suppressible with `--allow-partial`.
  - Declare an alternate output for `--scope all`, for example `{"count": integer, "partial": boolean}`. That is a declared class/shape switch.

  Don't print the bare integer with exit `0` and put a warning on stderr.
- **Fingerprint:** adding an optional flag is an additive change. It still has to change the schema fingerprint, but it doesn't bump the major version.

If the schema's `stderr_framing_description` doesn't already say on-failure-only, add: "On failure in machine mode, the structured error object is the only stderr content." That pins the empty-stderr-on-success behavior in the contract.

Add tests for two things:
- A snapshot of `note count --scope all --machine` success that checks stdout is the integer, stderr is empty and the exit is `0`.
- A failure case that checks stdout is empty and stderr holds exactly one error object.
