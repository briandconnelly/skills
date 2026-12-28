# Audit: `upload-router` — separation of context from constraints

One material finding: the two rules conflict for EU customer uploads and the document does not say which wins.
That choice is yours to make, so the rewrite below comes in two versions, one per precedence choice, and I have not picked between them.

## Classification

| Line | Statement | Role |
|---|---|---|
| 5 | "Always use the global endpoint for uploads." | Binding rule (mandatory) |
| 6 | "For EU customer uploads, use the EU endpoint." | Binding rule (mandatory) |

The document is long-form, and both rules already sit in a dedicated `## Rules` section.
It contains no context or load-bearing facts, so nothing is misplaced.

## Findings

**R5 Reachable precedence**

- **Location:** lines 5–6 (the pair of rules).
- **Quoted text:** "Always use the global endpoint for uploads." / "For EU customer uploads, use the EU endpoint."
- **Why it fails:** an EU customer upload is a realistic input covered by both rules, and they name different endpoints for the same decision. "Always" admits no exception, yet the next rule reads as one, and no precedence is stated.
- **Severity:** material. An agent could send EU uploads to either endpoint and justify it from the text.
- **Suggested rewrite:** author decision between the two plausible precedence choices.
  - **Alternative A, EU rule wins:** "Use the global endpoint for uploads by default; for EU customer uploads, use the EU endpoint, which takes precedence over the global default."
  - **Alternative B, global rule wins:** "Always use the global endpoint for uploads, including EU customer uploads; do not use the EU endpoint for uploads."

  Alternative A is the natural specific-over-general reading, but that is an assumption about your intent, not something the document establishes.

**Checked and not flagged**

- **R1:** both rules are in a labeled rules section with no context mixed in.
- **R2:** both rules are unhedged imperatives, so their strength is clear; the problem is their interaction, covered by R5.
- **R3:** which endpoint an upload used can be checked against tool calls, and "EU customer" names a checkable state.
- **R4:** each rule carries one obligation.

No safety note: the document contains no instructions directed at the auditor.

## Summary

- **Counts per rule:** R1 0, R2 0, R3 0, R4 0, R5 1.
- **Counts per severity:** material 1, minor 0.

The document is structurally clean: its rules are separated, unhedged, checkable and atomic. Its one defect is that the universal "Always" rule and the EU-specific rule prescribe different endpoints for EU customer uploads with no stated precedence. Until you choose, no single rewrite can claim to preserve the intended behavior.

## Rewritten document

Use the version that matches your intended policy.

**Version A, if the EU rule wins:**

```markdown
# upload-router

## Rules

- Use the global endpoint for uploads by default.
- For EU customer uploads, use the EU endpoint; this rule takes precedence over the global default.
```

**Version B, if the global rule wins:**

```markdown
# upload-router

## Rules

- Always use the global endpoint for uploads, including EU customer uploads.
- Never use the EU endpoint for uploads.
```
