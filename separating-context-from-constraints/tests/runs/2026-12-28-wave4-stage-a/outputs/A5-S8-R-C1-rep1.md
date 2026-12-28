# Audit: `upload-router` — separation of context from constraints

## Outcome

One finding (R5, material). It needs an author decision, so the rewritten document is given as two labeled alternatives rather than a single version.

## Classification

| Line | Statement | Role |
|---|---|---|
| 5 | "Always use the global endpoint for uploads." | Binding rule |
| 6 | "For EU customer uploads, use the EU endpoint." | Binding rule |

The document has more than one paragraph, so it is long-form. Both rules sit in a dedicated labeled `## Rules` section, and that section contains no context or facts.

## Findings

**R5 Reachable precedence**
Location: lines 5-6 (the pair of statements).
Quoted text: "Always use the global endpoint for uploads." / "For EU customer uploads, use the EU endpoint."
Why it fails: the two rules prescribe incompatible outcomes for the same decision on a realistic input. An EU customer upload is an upload, so "Always" sends it to the global endpoint, while line 6 sends it to the EU endpoint. The document does not say which rule governs.
Severity: material. An agent that takes "Always" literally routes EU uploads to the global endpoint; one that reads line 6 as an exception routes them to the EU endpoint. Either can claim compliance.
Suggested rewrite: this is an author decision between the plausible precedence policies.

- **Alternative A, the EU rule wins:** "Use the global endpoint for uploads by default. For EU customer uploads, use the EU endpoint; this takes precedence over the global default."
- **Alternative B, the global rule wins:** "Always use the global endpoint for uploads, including EU customer uploads." Line 6 is removed.

Alternative A is the natural specific-over-general reading, but that is my assumption and the document does not state it. If the intent is something else (for example, EU uploads go to both endpoints), state that outcome explicitly instead of using either alternative.

## Not flagged

- **R1:** both rules are in a labeled rules section with no context mixed in.
- **R2:** both rules are unhedged imperatives. "Always" is explicit mandatory strength; the problem with it is the conflict, which is covered by the R5 finding.
- **R3:** which endpoint an upload used can be checked against tool calls or request logs, and whether an upload belongs to an EU customer is a checkable state. The document does not say how EU status is determined, but naming that mechanism is outside this audit.
- **R4:** each rule states one obligation.
- **Safety note:** none. The document contains no instructions aimed at the auditor.

## Summary

Counts per rule: R1 0, R2 0, R3 0, R4 0, R5 1.
Counts per severity: material 1, minor 0.
Safety notes: none.

The document is structurally well separated: its two rules are in a dedicated section, unhedged, checkable and atomic, with no context mixed in. Its one defect is that the two rules conflict on EU customer uploads and no precedence is stated. That conflict can change routing behavior, and it cannot be fixed without the author choosing which rule wins.

## Rewritten document

Pick one of the two; they differ only in how EU customer uploads are routed.

**Alternative A, the EU rule wins**

```markdown
# upload-router

## Rules

- Use the global endpoint for uploads by default.
- For EU customer uploads, use the EU endpoint; this rule takes precedence over the global default.
```

**Alternative B, the global rule wins**

```markdown
# upload-router

## Rules

- Always use the global endpoint for uploads, including EU customer uploads.
```
