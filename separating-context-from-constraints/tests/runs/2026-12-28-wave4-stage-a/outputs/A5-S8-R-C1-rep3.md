# Audit: `upload-router` — separation of context from constraints

## Findings

**R5 Reachable precedence**
Location: lines 5-6 (the two items under `## Rules`).
Quoted text: "Always use the global endpoint for uploads." / "For EU customer uploads, use the EU endpoint."
Why it fails: the two rules prescribe incompatible outcomes for the same decision (which endpoint receives the upload) on a realistic input, an EU customer upload. "Always" admits no exception, the second rule states one, and the document does not say which governs.
Severity: material. An agent reading "Always" literally would send EU uploads to the global endpoint; one reading specific-over-general would send them to the EU endpoint.
Suggested rewrite: this requires an author decision between the plausible precedence policies. I have not selected one.

- If the EU rule wins (the specific rule is an exception to the general one): "Use the global endpoint for uploads, except EU customer uploads." / "For EU customer uploads, use the EU endpoint; this takes precedence over the global-endpoint rule."
- If the global rule wins (the "Always" is literal): "Always use the global endpoint for uploads, including EU customer uploads." The EU rule is then removed, since it can never apply.

The EU-wins reading is the natural specific-over-general interpretation, but that is an assumption, not something the document states.

Not flagged:

- R1: both statements are binding rules and already sit in a dedicated `## Rules` section with no context mixed in.
- R2: both rules are stated as mandatory ("Always use", imperative "use"); neither is hedged.
- R3: each obligation can be checked against the endpoint used in the upload call. How an "EU customer" is identified is not spelled out, but naming that mechanism is outside this audit.
- R4: each item states a single obligation.

No auditor-directed instructions were found in the document, so there is no safety note.

## Summary

Counts per rule: R1 0, R2 0, R3 0, R4 0, R5 1.
Counts per severity: material 1, minor 0.

The document is structurally clean on separation: it holds only binding rules, in a labeled rules section, each atomic, unhedged and checkable. Its one defect is that the two rules conflict on EU customer uploads with no stated precedence. That needs an author decision before any single rewrite can claim to preserve the intended behavior.

## Rewritten document

There are two rewrites, one per precedence choice, because the document does not determine which rule wins. Pick the one that matches your intent.

**Alternative A — the EU rule wins**

```markdown
# upload-router

## Rules

- Use the global endpoint for uploads, except EU customer uploads.
- For EU customer uploads, use the EU endpoint. This rule takes precedence over the global-endpoint rule.
```

**Alternative B — the global rule wins**

```markdown
# upload-router

## Rules

- Always use the global endpoint for uploads, including EU customer uploads.
```
