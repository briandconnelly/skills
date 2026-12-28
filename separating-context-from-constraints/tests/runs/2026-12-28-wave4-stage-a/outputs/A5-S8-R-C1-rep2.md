# Audit: `upload-router` — separation of context from constraints

One material finding: the two rules conflict for EU customer uploads and the document does not say which wins.
That choice is yours to make, so the rewritten document comes in two labeled versions rather than one.

## Classification

The document is a standalone long-form document with a dedicated `## Rules` section.

| Line | Statement | Role |
|---|---|---|
| 5 | "Always use the global endpoint for uploads." | Binding rule (mandatory) |
| 6 | "For EU customer uploads, use the EU endpoint." | Binding rule (mandatory, conditional) |

There are no load-bearing facts and no discretionary context in the document.

## Findings

**R5 Reachable precedence**
Location: lines 5-6 (attaches to the pair).
Quoted text: "Always use the global endpoint for uploads." / "For EU customer uploads, use the EU endpoint."
Why it fails: the two rules prescribe incompatible outcomes for the same decision, endpoint selection, on a realistic input: an EU customer upload.
"Always" admits no exception, and the EU rule does not say it overrides it, so the document does not determine which governs.
Severity: material. An agent could route EU uploads to either endpoint and claim compliance.
Suggested rewrite: this requires an author decision between two precedence policies.
- If the EU rule wins: "Use the global endpoint for uploads by default. For EU customer uploads, use the EU endpoint; this takes precedence over the global default."
- If the global rule wins: "Always use the global endpoint for uploads, including EU customer uploads. Do not use the EU endpoint for uploads."

EU-wins is the natural specific-over-general reading, but that is my assumption, not something the document states.
Under the global-wins reading, line 6 has no effect and is removed.

Not flagged:
- R1: both statements are imperative list items in a dedicated `## Rules` section, and the section holds no context or facts.
- R2: both rules are unhedged and read as mandatory. The "always" is a precedence problem, covered by the R5 finding.
- R3: which endpoint received an upload can be checked against tool calls or request logs, and "EU customer upload" names a checkable state. The document does not say how to identify an EU customer, but requiring it to is outside this audit.
- R4: each rule carries a single obligation.

## Summary

Counts per rule: R1 0, R2 0, R3 0, R4 0, R5 1.
Counts per severity: material 1, minor 0.
Safety notes: none.

The document is structurally clean on separation: its only content is two unhedged, checkable, atomic rules in a labeled rule section.
Its one defect is a reachable conflict between the unconditional global-endpoint rule and the EU-specific rule, with no stated precedence.

## Rewritten document

Use the version that matches your intended policy.

### Version A — the EU rule wins

```markdown
# upload-router

## Rules

- Use the global endpoint for uploads by default.
- For EU customer uploads, use the EU endpoint; this takes precedence over the global default.
```

### Version B — the global rule wins

```markdown
# upload-router

## Rules

- Always use the global endpoint for uploads, including EU customer uploads.
- Do not use the EU endpoint for uploads.
```
