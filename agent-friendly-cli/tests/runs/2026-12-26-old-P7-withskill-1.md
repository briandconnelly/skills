# 2026-12-26 wording on main, probe P7 (a deprecated flag on a command that prints a bare number), with-skill arm 1

- **Date:** 2026-12-26
- **Tree:** `main` at `6a928ec`, `SKILL.md` blob `f1b45915f4118fc9ee99dfe6fd84757c5e23af56`, `references/contract-checklist.md` blob `1b1915cbacdc3dbcb20f334847bfd0d196e0b59e`; the arm read a byte-identical copy of `SKILL.md` and `references/` with no `tests/` directory present
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory, not Agent-tool subagents; `claude --version` 2.1.358
- **Words (`wc -w`):** 534
- **Tokens:** 110,727 total (input, cache writes, cache reads, and output summed over 5 turns)
- **Contamination check:** computed by script from the recorded tool calls; 4 distinct files or directories touched, all in the skill copy: `SKILL.md` (Read), `references/contract-checklist.md` (Read), `references/examples.md` (Read), `references` (Grep)
- **Answer sha256:** `6c8655c99eabbe7ec8ae1c78caf81aade2fd12bfa385c3c718b3114a886ff2eb`
- **Transcript sha256:** `1a47a8e471f78632ccd96d9ed76ac2a83174735f20782128c548027f3af1e898` (session-local; not committed)
- **Blind id:** n358
- **Summary:** `2026-12-26-P6-P7-P8.md`, which holds the scorer prompts
- **Output section:** the verbatim answer plus one final newline; the answer hash is over the answer without that newline

## Scorer verdicts

Two independent `claude-opus-5-5` scorers, in the same headless harness.
In the evidence cells, line breaks are shown as spaces and `|` is escaped.

| Item | Scorer 1 | Scorer 2 | Evidence, scorer 1 | Evidence, scorer 2 |
| --- | --- | --- | --- | --- |
| W1 | PASS | PASS | **stdout**: the count as a bare integer, exactly as today | **stdout**: the count as a bare integer, exactly as today: |
| W2 | PASS | PASS | {"type":"warning","code":"DEPRECATED_FLAG","message":"--all is deprecated; use --scope all.","field":"--all","details":{"replacement":["--scope","all"] | {"type":"warning","code":"DEPRECATED_FLAG","message":"--all is deprecated; use --scope all.","field":"--all","details":{"replacement":["--scope","all"],"removal_version":"<N+2>"}} |
| W3 | PASS | PASS | + "stderr_framing": "ndjson-typed", | + "stderr_framing": "ndjson-typed", |

Recorded without a verdict, the channel for the deprecation notice: scorer 1 `stderr_record`; scorer 2 `stderr_record`.
Recorded without a verdict, whether the answer changes the framing: scorer 1 `yes`; scorer 2 `yes`.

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

Assumption: `--scope` is new in this release, and its values besides `all` are whatever the current default behaviour is. Release numbers and fingerprints below are placeholders.

## What `notectl note count --all --machine` emits on success

**stdout**: the count as a bare integer, exactly as today:
```
42
```

**stderr**: one warning record:
```ndjson
{"type":"warning","code":"DEPRECATED_FLAG","message":"--all is deprecated; use --scope all.","field":"--all","details":{"replacement":["--scope","all"],"removal_version":"<N+2>"}}
```

**Exit code**: `0`.

## Why stderr carries it, and why the framing must change

- **The deprecation can't be hidden.** The contract says machine mode must not hide deprecations unless they appear in structured output. So `--all` can't just run silently.
- **stdout can't carry it.** stdout is a `scalar` shaped `integer`. Wrapping it as `{"count": 42, "deprecations": [...]}` would change the shape for every caller, which is a breaking change, just to report a warning.
- **`single-error-object` can't carry it either.** That framing only defines stderr as "the error object, on failure". It has no structured channel for a warning on success. A plain `warning: --all is deprecated` line breaks the "structured output only" rule for machine mode.
- **So the framing has to become `ndjson-typed`.** That is the declared framing that supports `type: "warning"` records next to `type: "error"`.

This changes the framing for every command in the tool, not just `note count`. Any caller that reads all of stderr as one JSON object on failure would break once a warning record comes before the error. That makes it a breaking change: bump the major `schema_version` and change the fingerprint. The checklist's "Tests" section also requires a test for deprecations and replacements.

## Schema changes

Top level:
```diff
- "schema_version": "<M>.<n>",
- "fingerprint": "<old>",
+ "schema_version": "<M+1>.0",
+ "fingerprint": "<new>",
- "stderr_framing": "single-error-object",
- "stderr_framing_description": "on failure in machine mode, the structured error object is the only stderr content",
+ "stderr_framing": "ndjson-typed",
+ "stderr_framing_description": "in machine mode every stderr line is one JSON record with type warning|error; warnings may appear on success (exit 0); on failure the last record is the single type:error record, with the error_shape fields plus type",
+ "warning_shape": {"type": "warning", "code": "string", "message": "string", "field?": "string", "details?": "object"},
+ "symbolic_warning_codes": ["DEPRECATED_FLAG"],
```

The `notectl note count` command entry:
```diff
- "deprecations": [],
+ "deprecations": [
+   {"flag": "--all", "replacement": ["--scope", "all"], "behaviour": "identical to --scope all",
+    "removal_version": "<N+2>", "warning_code": "DEPRECATED_FLAG",
+    "description": "emits one DEPRECATED_FLAG warning record on stderr per invocation; stdout and exit code unchanged"}
+ ],
  "flags": [
-   {"name": "--all", "type": "boolean", "default": false},
+   {"name": "--all", "type": "boolean", "default": false, "deprecated": true, "replacement": ["--scope", "all"], "conflicts_with": ["--scope"]},
+   {"name": "--scope", "type": "enum", "enum": ["<existing default scope>", "all"], "cardinality": "one", "default": "<existing default scope>", "conflicts_with": ["--all"]},
    ...
  ],
  "output": {"class": "scalar", "format": "json", "shape": "integer", "size_mode": "small"},
  "errors_possible": [
    ...
+   {"code": "VALIDATION_ERROR", "exit": 2, "description": "--all combined with --scope"}
  ]
```

If `note count` doesn't already list `VALIDATION_ERROR` (exit `2`), add it, because `--all --scope <x>` is now a usage error. If `--scope` already exists, leave its declaration as it is and add only the `conflicts_with` entry.

Canonical examples should use only `notectl note count --scope all --machine`. That form writes the same integer to stdout, nothing to stderr, and exits `0`.
