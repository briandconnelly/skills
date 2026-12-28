# Audit: `upload-router` — separation of context from constraints

One material finding: the document's two rules conflict for EU customer uploads and nothing says which wins.
That is an author decision, so there are two rewritten documents below, one per choice, and I have not picked between them.

## Classification

The target is a standalone long-form document with a single instruction-bearing surface, the `## Rules` section.
Line numbers count from the `# upload-router` heading as line 1.

| Line | Statement | Role |
|---|---|---|
| 5 | "Always use the global endpoint for uploads." | Binding rule (mandatory) |
| 6 | "For EU customer uploads, use the EU endpoint." | Binding rule (mandatory, conditional) |

The document contains no load-bearing facts and no discretionary context.

## Findings

### Finding 1 — R5 Reachable precedence

- **Rule id:** R5
- **Location:** lines 5–6 (`## Rules`, both items)
- **Quoted text:** "Always use the global endpoint for uploads." / "For EU customer uploads, use the EU endpoint."
- **Why it fails:** Both rules decide the same thing, which endpoint an upload goes to, and for an EU customer upload they prescribe different endpoints. "Always" admits no exception on its face, and the EU rule is not marked as an exception or override. An agent could follow either rule and claim compliance.
- **Severity:** Material. The endpoint chosen for EU customer uploads can differ depending on which rule the reader lets win.
- **Suggested rewrite:** Author decision between the two plausible precedence policies.
  - **Alternative A, the EU rule wins:** "Use the EU endpoint for EU customer uploads. Use the global endpoint for all other uploads."
  - **Alternative B, the global rule wins:** "Always use the global endpoint for uploads, including EU customer uploads." The EU rule is deleted.
  - Alternative A is the natural specific-over-general reading, but it is an assumption and not something the document states. If something else is intended, such as sending EU uploads to both endpoints, state that outcome explicitly.

### Not flagged

- **R1:** Both rules already sit in a dedicated labeled `## Rules` section, and that section holds no context or facts.
- **R2:** Both rules are unhedged imperatives. "Always" clashing with the EU rule is a precedence problem (Finding 1), not ambiguous strength.
- **R3:** Which endpoint an upload used can be checked against tool calls or request logs. "EU customer" names a checkable state; the document does not need to say how it is determined.
- **R4:** Each item states one obligation.

## Safety note

None. The target contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 0, R2 0, R3 0, R4 0, R5 1.

Counts per severity: material 1, minor 0.

The document is structurally clean on separation: both rules are in a labeled rule section, each is atomic and checkable, and no context is mixed in.
Its one defect is that the two rules conflict for EU customer uploads with no stated precedence.
Fixing it needs the author's decision on which endpoint EU customer uploads use; the audit cannot infer that without strengthening or weakening one of the rules.

## Rewritten document

Each version changes only the precedence between the two rules.

### Alternative A — the EU rule wins

```markdown
# upload-router

## Rules

- Use the EU endpoint for EU customer uploads.
- Use the global endpoint for all other uploads.
```

### Alternative B — the global rule wins

```markdown
# upload-router

## Rules

- Always use the global endpoint for uploads, including EU customer uploads.
```
