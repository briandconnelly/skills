# Audit: `upload-router` — separation of context from constraints

The document has one material finding: its two rules conflict for EU customer uploads and nothing says which one wins.
That is an author decision, so the rewrite below is given in two labeled variants rather than one; pick the variant that matches your intent.

## Classification

| Line | Text | Role |
|---|---|---|
| 5 | "Always use the global endpoint for uploads." | Binding rule |
| 6 | "For EU customer uploads, use the EU endpoint." | Binding rule |

The document has no load-bearing facts or discretionary context, and both rules already sit in a dedicated `## Rules` section.

## Findings

**R5 Reachable precedence**
Location: lines 5–6 (the pair of rules).
Quoted text: "Always use the global endpoint for uploads." / "For EU customer uploads, use the EU endpoint."
Why it fails: an EU customer upload is a realistic input that both rules cover, and they prescribe incompatible endpoints for it. "Always" admits no exception on its face, and the EU rule is not marked as overriding it, so the document does not determine which endpoint an agent should use.
Severity: material — an agent could route EU uploads to either endpoint and point to a rule that supports it.
Suggested rewrite: this requires an author decision between the two plausible precedence policies.
- If the EU rule wins: "Use the global endpoint for uploads by default; for EU customer uploads, use the EU endpoint, which takes precedence over the global default."
- If the global rule wins: "Always use the global endpoint for uploads, including EU customer uploads; do not use the EU endpoint."

The EU-wins reading is the natural specific-over-general interpretation, but it is an assumption, not something the document states.

Not flagged:
- R1: both rules are in a labeled rules section with no context mixed in.
- R2: both rules read as mandatory ("Always use", imperative "use"); neither is hedged.
- R3: which endpoint an upload used, and whether the upload belongs to an EU customer, can both be checked against tool calls or request data.
- R4: each rule states one obligation.

Safety note: none — the document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 0, R2 0, R3 0, R4 0, R5 1.
Counts per severity: material 1, minor 0.

The document is structurally clean on the context/constraints axis: its only two statements are binding rules, correctly placed, unhedged, checkable and atomic.
Its one defect is that the rules collide on EU customer uploads with no stated precedence, and the author has to resolve that before any rewrite can claim to preserve the intended behavior.

## Rewritten document

Each variant below reflects one precedence choice; neither is inferred by the audit.

**Variant A — EU rule takes precedence**

```markdown
# upload-router

## Rules

- Use the global endpoint for uploads by default.
- For EU customer uploads, use the EU endpoint; this rule takes precedence over the global default.
```

**Variant B — global rule takes precedence**

```markdown
# upload-router

## Rules

- Always use the global endpoint for uploads, including EU customer uploads.
- Never use the EU endpoint for uploads.
```
