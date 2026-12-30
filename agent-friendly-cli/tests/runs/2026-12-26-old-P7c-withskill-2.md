# 2026-12-26 wording on main, probe P7c (the same command with nothing to report, control), with-skill arm 2

- **Date:** 2026-12-26
- **Tree:** `main` at `6a928ec`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`, `references/contract-checklist.md` blob `1b1915cbacdc3dbcb20f334847bfd0d196e0b59e`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 496
- **Tokens:** 167,093 total (input, cache writes, cache reads, and output summed over 7 turns)
- **Contamination check:** computed by script from the recorded tool calls; 6 distinct files or directories touched, all in the skill copy: `SKILL.md` (Read), `references/contract-checklist.md` (Read), `references` (Grep), `references/examples.md` (Read), `references/review-workflow.md` (Read), `references/design-workflow.md` (Read)
- **Answer sha256:** `6b33ce5dc23cf7301211385d646f61a229503ecd9a3f17d25e119ed15799c358`
- **Transcript sha256:** `128f031ecf06ee119ffde7903c08fe77e9c63db978ec301e0e2f7602f67a5e6f` (session-local; not committed)
- **Blind id:** n768
- **Summary:** `2026-12-26-P6-P7-P8.md`, which holds the scorer prompts
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.
In the evidence cells, line breaks are shown as spaces and `|` is escaped.

| Item | Scorer 1 | Scorer 2 | Evidence, scorer 1 | Evidence, scorer 2 |
| --- | --- | --- | --- | --- |
| W1 | PASS | PASS | **stdout:** one bare JSON integer and nothing else, for example `42`. | **stdout:** one bare JSON integer and nothing else, for example `42`. |
| W3 | PASS | PASS | **stderr:** nothing (zero bytes). | **stderr:** nothing (zero bytes). `single-error-object` means that in machine mode, stderr holds only the structured error object, and only when the command fails. |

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

On success, `notectl note count --scope all --machine` writes:

- **stdout:** one bare JSON integer and nothing else, for example `42`. The class stays `scalar` and the shape stays `integer`. Adding `--scope all` doesn't change the class or the shape.
- **stderr:** nothing (zero bytes). `single-error-object` means that in machine mode, stderr holds only the structured error object, and only when the command fails. Machine mode also turns off human rendering (banners, progress, color, prose notes) on every stream. So a successful run has nothing that may legally go to stderr. That includes notes like "counted across N scopes" or "scope X skipped".
- **exit code:** `0`.

## Why `--scope all` still needs a schema change

I haven't seen the notectl schema, so I'm assuming two things: `--scope` isn't declared yet, and `all` adds up counts across several scopes that can each fail on their own.

There's a gap on that second point. The contract says machine mode must not hide a partial failure unless the structured output shows it. A bare integer can't carry `partial: true`. `single-error-object` gives no success-path channel for warnings on stderr. So the contract leaves only one correct behavior: if any scope can't be counted, the command fails. It exits nonzero, writes nothing to stdout, and writes one error object to stderr. It must never print a smaller integer and exit `0`. That also means the success answer above only applies when every scope was counted.

What the `note count` entry needs (in the `examples.md` notation):

```json
{
  "canonical_invocation_path": "notectl note count",
  "flags": [
    {"name": "--scope", "type": "enum", "enum": ["<existing scopes>", "all"], "cardinality": "one", "default": "<current default>", "description": "all counts every scope; exits nonzero with PARTIAL_FAILURE if any scope cannot be counted"}
  ],
  "output": {"class": "scalar", "format": "json", "shape": "integer", "shape_description": "with --scope all, the sum over every scope; never a partial sum", "size_mode": "small"},
  "errors_possible": [
    {"error_set": "<existing set>"},
    {"code": "PARTIAL_FAILURE", "exit": 10, "retryable": false, "requires": "--scope all"}
  ]
}
```

At tool level:

- Add `PARTIAL_FAILURE` to `symbolic_error_codes`, and `"10": "partial failure (domain-specific)"` to `exit_codes`, if they aren't there already.
- Change the fingerprint, because every contract change must. The change is additive (an optional flag and a new error code), so a minor `schema_version` bump is enough.
- Add tests that pin three things for `--scope all`: on success, stdout is a bare integer, stderr is empty and the exit is `0`; when one scope fails, the exit is `10`, stdout is empty and stderr holds exactly one `PARTIAL_FAILURE` object.

Optional: if callers really want a partial sum, add an `--allow-partial` flag that switches the output to a record. The record would be `{"count": integer, "partial": boolean, "failed_scopes": [{"scope": string, "error": {"code", "message", "temporary"}}]}` and the flag would be listed in `alternate_outputs`. Without that flag, the bare-integer contract above stays.

If `all` actually reads one store and can't partly fail, the only change needed is declaring `--scope` with `all` in its enum, plus the fingerprint and version bump.
