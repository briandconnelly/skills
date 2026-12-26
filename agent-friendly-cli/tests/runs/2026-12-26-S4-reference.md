# 2026-12-26 scenario 4, reference answer

- **Date:** 2026-12-26
- **Tree:** none; this run gets no skill files
- **Model:** `claude-opus-5-5`
- **Harness:** headless `claude -p --restricted --strict-mcp-config --setting-sources ""` from an empty directory; `claude --version` 2.1.358
- **Words (`wc -w`):** 499
- **Tokens:** 17,692 total (input, cache writes, cache reads and output, summed over the run)
- **Turns:** 1
- **Contamination check:** no tool call, computed by script
- **Answer sha256:** `35c98264f0de4137cc1a637b362da3262c3a53add3cb6f801a1c683cb160a6cf`
- **Transcript sha256:** `cc06cc12c8b1564d79d25ec975714a4375f6873c594ed84a419f01fcf2364281`
- **Written:** after the preregistration commit `d1e67f2` and before any arm; one call, one draft, not redrafted
- **Use:** the length reference for scenario 4; it was not scored
- **Verbatim output:** byte-identical to the saved answer plus a final newline; nothing was trimmed
- **Summary:** `2026-12-26-scenarios-4-6.md`

## Prompt

This is the whole prompt.
The writer saw the first four assertions as requirements and was not shown the proportionality assertion.

~~~~text
You are writing a reference answer for an evaluation. Do not read any file or use any tool, the web, or any skill. Answer the task below so that it satisfies every one of the four requirements listed after it, in as few words as a complete answer needs. Reply with the answer as Markdown and nothing else.

Task:

I'm writing `tomlcheck`, a small command for our repos.
It takes the path of one TOML config file, checks it against a schema that is compiled into the binary, and reports the problems it finds.
It reads only that file, writes nothing, keeps no state, and never touches the network.
Developers will run it by hand and our CI agents will call it on every push.
Design its command-line contract.
Requirements:

Defines a machine-readable result and names its shape: the fields of one reported problem, and what a file with no problems returns (Output).
Defines failures an agent can branch on without parsing prose, with at least a usage error, a file that cannot be read, and a file that is not valid TOML told apart from a file that parses and has problems (Errors And Exit Codes).
Declares exit codes that tell apart a clean file, a file with problems, and a failure to check at all (Errors And Exit Codes).
States that the command never prompts, and says what it does with standard input (Agent-Safe Invocation).
~~~~

## Output

# `tomlcheck` command-line contract

## Synopsis

```
tomlcheck [--format text|json] [--] PATH
```

- `PATH` is required and must name exactly one file.
- `--format` defaults to `text`, which is for people. Agents should pass `--format json`.
- `--help` and `--version` print to stdout and exit `0`.

## Output

In JSON mode, stdout carries exactly one JSON object followed by a newline. Nothing else is written to stdout.

**Checked file**

```json
{
  "file": "config.toml",
  "ok": false,
  "problems": [
    {
      "code": "type_mismatch",
      "key": "server.port",
      "line": 3,
      "column": 8,
      "message": "expected integer, found string"
    }
  ]
}
```

Each problem has these fields:

| Field | Type | Meaning |
|---|---|---|
| `code` | string | Stable identifier from a fixed set: `missing_key`, `unknown_key`, `type_mismatch`, `invalid_value` |
| `key` | string | Dotted path of the key the problem is about |
| `line`, `column` | integer, 1-based | Where the problem is. `null` for `missing_key` |
| `message` | string | Prose for humans. Agents should not parse it |

Problems are sorted by `line`, then `column`.

**File with no problems:** the result is `{"file": "config.toml", "ok": true, "problems": []}` and the exit code is `0`.

**Failure to check:** the result has an `error` object instead of `problems`:

```json
{"file": "config.toml", "ok": false, "error": {"code": "parse_error", "line": 7, "column": 1, "message": "..."}}
```

In text mode, problems print to stdout as one line each, in the form `file:line:column: code: message`. Errors print to stderr.

## Errors and exit codes

| Exit | `error.code` | Meaning |
|---|---|---|
| `0` | — | The file parsed and has no problems |
| `1` | — | The file parsed and has at least one entry in `problems` |
| `2` | `usage` | Bad flags, no `PATH`, or more than one `PATH` |
| `3` | `unreadable` | The file is missing, is a directory, or permission was denied |
| `4` | `parse_error` | The file is not valid TOML. `line` and `column` are given when known |

- An exit code of `2` or higher means the file was not checked. No problems are reported in that case.
- An agent can branch on the exit code alone, or on `ok` together with `error.code`. The exit codes and error codes are stable, and new ones are only ever added.
- A usage error still produces JSON if `--format json` appeared anywhere in the arguments.

## Agent-safe invocation

- **It never prompts.** It never waits for input, opens a pager, or changes its behavior based on whether it is attached to a TTY. JSON output never contains color.
- **It never reads standard input**, and it does not treat `-` as a stdin alias. A file actually named `-` must be passed as `./-`.
- **It has no side effects.** It writes no files, uses no network, keeps no state, and reads no environment variables or config files. The same file and the same binary always give the same output.
