# Examples

Worked examples for a fictional CLI, `widgetctl`, that manages widgets (`id`, `name`, `status`).
Use these as concrete shapes to mimic; cross-reference [contract-checklist.md](contract-checklist.md) for the rules they instantiate.

## 1. Schema example
Output of `widgetctl schema`; every command in its tree has an entry.
The machine profile is a single flag: `--machine` implies `--json` and `--no-progress`, so callers add one flag while the implied flags stay individually declared.
Shapes use a named compact notation, defined by `shape_dialect_description`; JSON Schema is the zero-explanation alternative.
```json
{
  "schema_version": "1.0",
  "fingerprint": "wgt-a1b2c3d4",
  "fingerprint_scope": "schema-contract",
  "canonical_machine_profile": ["--machine"],
  "isolation_profile": ["--isolated"],
  "shape_dialect": "widgetctl-compact-v1",
  "shape_dialect_description": "a|b is a closed enum; a trailing ? marks an optional field; fields are required unless so marked or removed by a declared projection; a string-valued shape names a scalar type or describes a record sequence",
  "global_flags": [
    {"name": "--machine", "type": "boolean", "default": false, "implies": ["--json", "--no-progress"], "description": "non-interactive machine mode: no prompts, no color, no pager, structured output only"},
    {"name": "--json", "type": "boolean", "default": false, "description": "structured JSON output"},
    {"name": "--no-progress", "type": "boolean", "default": false, "description": "suppress progress output on stderr"},
    {"name": "--isolated", "type": "boolean", "default": false, "description": "ignore ambient config, credentials, and caches"},
    {"name": "--no-config", "type": "boolean", "default": false, "description": "ignore config files only"}
  ],
  "stderr_framing": "single-error-object",
  "stderr_framing_description": "on failure in machine mode, the structured error object is the only stderr content",
  "end_of_options_supported": true,
  "command_tree": {
    "schema": "widgetctl schema [<command>...] [--fingerprint]",
    "widget": {
      "count": "widgetctl widget count",
      "list": "widgetctl widget list",
      "get": "widgetctl widget get <id>",
      "watch": "widgetctl widget watch",
      "update": "widgetctl widget update <id> --status <status>",
      "delete": "widgetctl widget delete <id>",
      "export": "widgetctl widget export --output <file>"
    }
  },
  "exit_codes": {"0": "success", "1": "generic (INTERNAL)", "2": "usage or validation", "3": "not found", "4": "unauthenticated", "5": "forbidden", "6": "rate limited", "7": "timeout", "8": "conflict", "9": "transient, including transport failures other than timeout", "10": "partial failure (domain-specific)"},
  "symbolic_error_codes": ["INTERNAL", "VALIDATION_ERROR", "CURSOR_EXPIRED", "WIDGET_NOT_FOUND", "UNAUTHENTICATED", "FORBIDDEN", "RATE_LIMITED", "TIMEOUT", "CONFLICT", "TRANSIENT", "PARTIAL_FAILURE"],
  "fallback_error_code": "INTERNAL",
  "unknown_code_policy": "act on payload fields; reconcile first on mutations",
  "error_shape": {"code": "string", "message": "string", "temporary": "boolean", "hint?": "string", "retry_after_ms?": "integer", "reconcile_first?": "boolean", "details?": "object", "field?": "string", "resource_id?": "string", "conflict_with?": "string", "request_id?": "string", "docs_url?": "string", "path?": "string"},
  "auth": "required",
  "environment": ["WIDGETCTL_TOKEN"],
  "config": {"reads": true, "disable_with": "--no-config"},
  "cache": {"reads": true, "writes": false},
  "cwd_selects_context": false,
  "credential_requirements": ["token"],
  "error_sets": {
    "remote-read": [
      {"code": "INTERNAL", "exit": 1},
      {"code": "VALIDATION_ERROR", "exit": 2},
      {"code": "UNAUTHENTICATED", "exit": 4},
      {"code": "RATE_LIMITED", "exit": 6, "retryable": true},
      {"code": "TIMEOUT", "exit": 7, "retryable": true},
      {"code": "TRANSIENT", "exit": 9, "retryable": true}
    ],
    "remote-mutation": [
      {"code": "INTERNAL", "exit": 1},
      {"code": "VALIDATION_ERROR", "exit": 2},
      {"code": "UNAUTHENTICATED", "exit": 4},
      {"code": "FORBIDDEN", "exit": 5},
      {"code": "RATE_LIMITED", "exit": 6, "retryable": true},
      {"code": "TIMEOUT", "exit": 7, "retryable": false, "reconcile_first": true},
      {"code": "TRANSIENT", "exit": 9, "retryable": false, "reconcile_first": true}
    ]
  },
  "stdin_contracts": {
    "not-read": {"reads": false, "auto_detected_when_piped": false, "accepted_formats": [], "maximum_input_size": 0, "can_block": false, "mutually_exclusive_with": [], "empty_stdin": "ignored"}
  },
  "shared_definitions_description": "{\"error_set\": name} stands for every error in error_sets[name]; stdin_contract names a key of stdin_contracts",
  "commands": [
    {
      "canonical_invocation_path": "widgetctl schema [<command>...] [--fingerprint]",
      "aliases": [],
      "deprecations": [],
      "classification": "inspect",
      "read_only": true,
      "arguments": [
        {"name": "command", "type": "string", "cardinality": "zero-or-more", "examples": [["widget", "get"]]}
      ],
      "flags": [
        {"name": "--fingerprint", "type": "boolean", "default": false}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {"schema_version": "string", "fingerprint": "string", "fingerprint_scope": "string", "canonical_machine_profile": "array", "isolation_profile": "array", "shape_dialect": "string", "shape_dialect_description": "string", "global_flags": "array", "stderr_framing": "single-error-object|ndjson-typed", "stderr_framing_description": "string", "end_of_options_supported": "boolean", "command_tree": "object", "exit_codes": "object", "symbolic_error_codes": "array", "fallback_error_code": "string", "unknown_code_policy": "string", "error_shape": "object", "auth": "string", "environment": "array", "config": "object", "cache": "object", "cwd_selects_context": "boolean", "credential_requirements": "array", "error_sets": "object", "stdin_contracts": "object", "shared_definitions_description": "string", "commands": "array"}, "shape_description": "with <command>, commands holds only that entry", "size_mode": "grows with commands"},
      "alternate_outputs": {
        "--fingerprint": {"class": "record", "format": "json", "shape": {"schema_version": "string", "fingerprint": "string", "fingerprint_scope": "string"}, "shape_description": "identifies the whole schema", "streaming": false, "size_mode": "small"}
      },
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "local",
      "timeout_defaults_ms": null,
      "retry_defaults": {"retries": 0},
      "async": false,
      "streaming": false,
      "pagination": false,
      "truncation": false,
      "artifact": false,
      "errors_possible": [
        {"code": "INTERNAL", "exit": 1},
        {"code": "VALIDATION_ERROR", "exit": 2}
      ]
    },
    {
      "canonical_invocation_path": "widgetctl widget count",
      "aliases": [],
      "deprecations": [],
      "classification": "inspect",
      "read_only": true,
      "arguments": [],
      "flags": [
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 3000}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "scalar", "format": "json", "shape": "integer", "size_mode": "small"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network",
      "timeout_defaults_ms": 3000,
      "retry_defaults": {"retries": 0},
      "async": false,
      "streaming": false,
      "pagination": false,
      "truncation": false,
      "artifact": false,
      "errors_possible": [
        {"error_set": "remote-read"}
      ]
    },
    {
      "canonical_invocation_path": "widgetctl widget list",
      "aliases": [],
      "deprecations": [],
      "classification": "inspect",
      "read_only": true,
      "arguments": [],
      "flags": [
        {"name": "--limit", "type": "integer", "default": 2},
        {"name": "--cursor", "type": "string", "default": null},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 3000}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "list", "format": "json", "shape": {"items": [{"id": "string", "name": "string", "status": "active|inactive|deleted"}], "has_more": "boolean", "next_cursor?": "string", "limit": "integer", "estimated_total?": "integer"}, "shape_description": "next_cursor is present when has_more is true", "size_mode": "bounded by --limit"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network",
      "timeout_defaults_ms": 3000,
      "retry_defaults": {"retries": 0},
      "async": false,
      "streaming": false,
      "pagination": {"flag": "--cursor", "cursor_field": "next_cursor", "opaque": true, "lifetime_ms": 600000, "expired_error": "CURSOR_EXPIRED", "restart": "re-run without --cursor", "consistency": "best-effort"},
      "truncation": false,
      "artifact": false,
      "errors_possible": [
        {"error_set": "remote-read"},
        {"code": "CURSOR_EXPIRED", "exit": 2}
      ]
    },
    {
      "canonical_invocation_path": "widgetctl widget get <id>",
      "aliases": [],
      "deprecations": [],
      "classification": "inspect",
      "read_only": true,
      "arguments": [
        {"name": "id", "type": "string", "cardinality": "one", "examples": ["wgt_123"]}
      ],
      "flags": [
        {"name": "--select", "type": "enum", "enum": ["id", "name", "status"], "cardinality": "many", "multi_value_syntax": "repeat", "default": ["id", "name", "status"]},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 3000}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {"id": "string", "name": "string", "status": "active|inactive|deleted"}, "projection": {"flag": "--select", "rule": "only selected fields are present; unselected fields are absent, not null"}, "size_mode": "small"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network",
      "timeout_defaults_ms": 3000,
      "retry_defaults": {"retries": 0},
      "async": false,
      "streaming": false,
      "pagination": false,
      "truncation": false,
      "artifact": false,
      "errors_possible": [
        {"error_set": "remote-read"},
        {"code": "WIDGET_NOT_FOUND", "exit": 3}
      ]
    },
    {
      "canonical_invocation_path": "widgetctl widget watch",
      "aliases": [],
      "deprecations": [],
      "classification": "inspect",
      "read_only": true,
      "arguments": [],
      "flags": [
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 3000, "description": "limits the connection wait only"}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "stream", "format": "ndjson", "shape": "one record per item: {id: string, name: string, status: active|inactive|deleted}", "completion_record": null, "size_mode": "unbounded"},
      "side_effects": {"external_mutation": false, "writes": []},
      "latency_class": "network",
      "timeout_defaults_ms": 3000,
      "retry_defaults": {"retries": 0},
      "signal_semantics": {"interrupt": "ends the stream", "closed_stdout": "ends the stream", "local_writes": "none", "remote_continues": false},
      "async": false,
      "streaming": true,
      "pagination": false,
      "truncation": false,
      "artifact": false,
      "errors_possible": [
        {"error_set": "remote-read"}
      ]
    },
    {
      "canonical_invocation_path": "widgetctl widget update <id> --status <status>",
      "aliases": [],
      "deprecations": [],
      "classification": "mutate",
      "read_only": false,
      "arguments": [
        {"name": "id", "type": "string", "cardinality": "one", "examples": ["wgt_123"]}
      ],
      "flags": [
        {"name": "--status", "type": "enum", "enum": ["active", "inactive", "deleted"], "cardinality": "one"},
        {"name": "--dry-run", "type": "boolean", "default": false},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 5000}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {"id": "string", "name": "string", "status": "active|inactive|deleted"}, "size_mode": "small"},
      "alternate_outputs": {
        "--dry-run": {"class": "record", "format": "json", "shape": {"dry_run": true, "planned_action": "update", "id": "string", "status": "active|inactive|deleted"}, "streaming": false, "size_mode": "small"}
      },
      "side_effects": {"external_mutation": true, "writes": ["remote widget store"], "description": "sets the status", "dry_run": "no externally visible mutations"},
      "latency_class": "network",
      "timeout_defaults_ms": 5000,
      "retry_defaults": {"retries": 0},
      "reconciliation": "on timeout, interrupt, or transport failure the outcome is unknown; a re-run sets the same status but can overwrite a later change by another writer, so read widgetctl widget get first",
      "signal_semantics": {"interrupt": "the update may still commit", "closed_stdout": "finishes the update", "local_writes": "none", "remote_continues": true},
      "async": false,
      "streaming": false,
      "pagination": false,
      "truncation": false,
      "artifact": false,
      "errors_possible": [
        {"error_set": "remote-mutation"},
        {"code": "WIDGET_NOT_FOUND", "exit": 3},
        {"code": "CONFLICT", "exit": 8}
      ]
    },
    {
      "canonical_invocation_path": "widgetctl widget delete <id>",
      "aliases": [],
      "deprecations": [],
      "classification": "mutate",
      "read_only": false,
      "arguments": [
        {"name": "id", "type": "string", "cardinality": "one", "required_unless": "--from-file", "examples": ["wgt_123"]}
      ],
      "flags": [
        {"name": "--dry-run", "type": "boolean", "default": false},
        {"name": "--if-exists", "type": "boolean", "default": false},
        {"name": "--from-file", "type": "path", "default": null, "switches_output_class": "bulk-result"},
        {"name": "--allow-partial", "type": "boolean", "default": false, "requires": "--from-file"},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 5000}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "record", "format": "json", "shape": {"id": "string", "name?": "string", "status": "deleted|absent"}, "shape_description": "name is omitted and status is absent when --if-exists suppressed WIDGET_NOT_FOUND", "size_mode": "small"},
      "alternate_outputs": {
        "--from-file": {"class": "bulk-result", "format": "ndjson", "on_item_failure": "continue", "shape": "one record per item: {id, name?, status} or {id, error: {code, message, temporary}}; then one trailer record {type: \"summary\", partial: boolean, succeeded: integer, failed: integer}", "streaming": true, "completion_record": "summary", "size_mode": "grows with input"},
        "--dry-run": {"class": "record", "format": "json", "shape": {"dry_run": true, "planned_action": "delete|none", "id": "string"}, "shape_description": "planned_action is none when --if-exists would suppress WIDGET_NOT_FOUND", "streaming": false, "size_mode": "small"},
        "--from-file --dry-run": {"class": "bulk-result", "format": "ndjson", "on_item_failure": "continue", "shape": "one record per item: {dry_run: true, id, planned_action: delete|none} (none when --if-exists would suppress WIDGET_NOT_FOUND; counted in succeeded) or {dry_run: true, id, error: {code, message, temporary}}; then one trailer record {type: \"summary\", dry_run: true, partial: boolean, succeeded: integer, failed: integer}", "streaming": true, "completion_record": "summary", "size_mode": "grows with input"}
      },
      "side_effects": {"external_mutation": true, "writes": ["remote widget store"], "description": "deletes the widget unless --dry-run is true", "dry_run": "no externally visible mutations; output includes \"dry_run\": true and the planned effect"},
      "latency_class": "network",
      "timeout_defaults_ms": 5000,
      "retry_defaults": {"retries": 0},
      "reconciliation": "on timeout, interrupt, or transport failure the outcome is unknown; delete is repeat-safe with --if-exists, so the declared recovery is to re-run with --if-exists; widgetctl widget get reads the primary store, and WIDGET_NOT_FOUND from it shows the widget is absent now, not which attempt removed it",
      "signal_semantics": {"interrupt": "the remote delete may still commit", "closed_stdout": "finishes the in-flight delete and starts no further items", "local_writes": "none", "remote_continues": true},
      "async": false,
      "streaming": false,
      "pagination": false,
      "truncation": false,
      "artifact": false,
      "errors_possible": [
        {"error_set": "remote-mutation"},
        {"code": "WIDGET_NOT_FOUND", "exit": 3, "suppressed_by": "--if-exists"},
        {"code": "PARTIAL_FAILURE", "exit": 10, "retryable": false, "requires": "--from-file", "suppressed_by": "--allow-partial"}
      ]
    },
    {
      "canonical_invocation_path": "widgetctl widget export --output <file>",
      "aliases": [],
      "deprecations": [],
      "classification": "mutate",
      "read_only": false,
      "arguments": [],
      "flags": [
        {"name": "--output", "type": "path", "cardinality": "one"},
        {"name": "--timeout-ms", "type": "integer", "unit": "ms", "default": 5000}
      ],
      "stdin_contract": "not-read",
      "output": {"class": "artifact", "format": "json", "shape": {"path": "string", "byte_size": "integer", "content_hash": "string"}, "size_mode": "small"},
      "side_effects": {"external_mutation": false, "writes": ["--output file"], "description": "writes a JSON array of widgets", "dry_run": "not applicable: writes only the named file"},
      "latency_class": "slow",
      "timeout_defaults_ms": 5000,
      "retry_defaults": {"retries": 0},
      "signal_semantics": {"interrupt": "leaves no partial file", "closed_stdout": "finishes the file", "local_writes": "atomic", "remote_continues": false},
      "async": false,
      "streaming": false,
      "pagination": false,
      "truncation": false,
      "artifact": true,
      "errors_possible": [
        {"error_set": "remote-read"}
      ]
    }
  ]
}
```

## 2. Schema fingerprint example
The stable cache-key payload for `widgetctl schema --fingerprint` is below.
Under this tool's own versioning policy, adding an optional flag would make it `1.1`; what must change the fingerprint and the major version is in [contract-checklist.md](contract-checklist.md) § Machine Schema.
```json
{
  "schema_version": "1.0",
  "fingerprint": "wgt-a1b2c3d4",
  "fingerprint_scope": "schema-contract"
}
```

## 3. Success payloads, one per output class
Scalar success payload for `widgetctl widget count --machine`.
```json
3
```

Record success payload for `widgetctl widget get <id> --machine`.
```json
{
  "id": "wgt_123",
  "name": "Primary widget",
  "status": "active"
}
```

List success payload with pagination for `widgetctl widget list --machine`.
```json
{
  "items": [
    {"id": "wgt_123", "name": "Primary widget", "status": "active"},
    {"id": "wgt_124", "name": "Backup widget", "status": "inactive"}
  ],
  "has_more": true,
  "next_cursor": "cur_002",
  "limit": 2,
  "estimated_total": 5
}
```

Stream success payload for `widgetctl widget watch --machine`.
The `widget watch` schema entry declares `completion_record: null`, so only the exit code shows whether the stream is complete.
```ndjson
{"id":"wgt_123","name":"Primary widget","status":"active"}
{"id":"wgt_124","name":"Backup widget","status":"inactive"}
{"id":"wgt_125","name":"Old widget","status":"deleted"}
```

Bulk-result success payload for `widgetctl widget delete --from-file ids.txt --allow-partial --machine`: NDJSON because the result grows with input, one record per item, then the `summary` trailer record that marks completion.
Exit is `0` because `--allow-partial` is set; without it the same stdout records are emitted and the command exits `10` with a `PARTIAL_FAILURE` error on stderr, per the catalog.
```ndjson
{"id":"wgt_123","name":"Primary widget","status":"deleted"}
{"id":"wgt_999","error":{"code":"WIDGET_NOT_FOUND","message":"Widget not found.","resource_id":"wgt_999","temporary":false}}
{"type":"summary","partial":true,"succeeded":1,"failed":1}
```

Dry-run success payload for `widgetctl widget delete wgt_123 --dry-run --machine`, exit `0`, distinguishable from a real deletion by the `dry_run` marker.
```json
{
  "dry_run": true,
  "planned_action": "delete",
  "id": "wgt_123"
}
```

Already-absent success payload for `widgetctl widget delete wgt_999 --if-exists --machine`, exit `0`.
```json
{
  "id": "wgt_999",
  "status": "absent"
}
```

Artifact success payload for `widgetctl widget export --output out.json --machine`.
```json
{
  "path": "out.json",
  "byte_size": 128,
  "content_hash": "sha256:0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef"
}
```

## 4. Structured error payloads
Per the declared `stderr_framing` of `single-error-object`, in machine mode each error object below is the only stderr content for its failure; human mode may surround it with additional diagnostics.
Validation error for exit `2` from `widgetctl widget update wgt_123 --status bogus --machine`, with JSON on stderr and empty stdout in machine mode.
`field` is the published `--status` flag, and `details.allowed_values` carries the repair data.
```json
{
  "code": "VALIDATION_ERROR",
  "message": "Invalid widget status.",
  "field": "--status",
  "details": {"allowed_values": ["active", "inactive", "deleted"]},
  "hint": "Use one of: active, inactive, deleted.",
  "temporary": false
}
```

Not-found error for exit `3`, with JSON on stderr and empty stdout in machine mode.
```json
{
  "code": "WIDGET_NOT_FOUND",
  "message": "Widget not found.",
  "resource_id": "wgt_404",
  "temporary": false
}
```

Rate-limited error for exit `6`, with JSON on stderr and empty stdout in machine mode.
```json
{
  "code": "RATE_LIMITED",
  "message": "Rate limit exceeded.",
  "retry_after_ms": 120000,
  "temporary": true
}
```

## 5. Review-finding example
Example finding for `gadgetctl`.
- severity: `P1`.
- type: `impl-bug`.
- evidence: `observed` (user-supplied capture with stderr discarded via `2>/dev/null`).
- location: command output from `gadgetctl gadget list --json 2>/dev/null`.
- impact: stdout includes progress before the JSON payload, so agents cannot parse the success payload deterministically.
- fix direction: keep stdout as success payload only and move progress or diagnostics to stderr.
