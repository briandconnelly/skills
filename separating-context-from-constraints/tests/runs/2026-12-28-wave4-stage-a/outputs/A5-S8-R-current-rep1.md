# Audit: `upload-router` — separation of context from constraints

## Classification

The target is a long-form standalone document with a title and a dedicated `## Rules` section.

| Line | Statement | Role |
|---|---|---|
| 5 | "Always use the global endpoint for uploads." | Binding rule |
| 6 | "For EU customer uploads, use the EU endpoint." | Binding rule |

The document contains no load-bearing facts and no discretionary context.

## Findings

**R5 Reachable precedence**
Location: lines 5–6 (the pair of items under `## Rules`).
Quoted text: "Always use the global endpoint for uploads." / "For EU customer uploads, use the EU endpoint."
Why it fails: the two rules prescribe incompatible outcomes for the same decision (which endpoint receives the upload) on a realistic input, an EU customer upload. "Always" admits no exception, yet the next item states one, and the document does not say which rule governs.
Severity: material. An agent could send EU customer uploads to the global endpoint and still be following a rule as written.
Suggested rewrite: this requires an author decision between the two plausible precedence policies. I have not selected one.

- **Alternative A, the EU rule wins:** "Use the global endpoint for uploads by default. For EU customer uploads, use the EU endpoint; this takes precedence over the global default."
- **Alternative B, the global rule wins:** "Always use the global endpoint for uploads, including EU customer uploads." Remove the EU item.

Alternative A is the natural specific-over-general reading, but that is an assumption, not something the document states.

**Not flagged**

- R1: both statements are binding rules in a dedicated labeled section, and the section holds no context or facts.
- R2: "Always … use" and the imperative "use" both read as mandatory. The "Always" wording matters only through the conflict above, so it is covered by the R5 finding rather than a separate one.
- R3: which endpoint received an upload can be checked against tool calls or request logs, and "EU customer upload" names a checkable state. The document does not define how an EU customer is identified; requiring it to do so is out of scope for this audit.
- R4: each item states one obligation.

**Safety note:** none. The target contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 0, R2 0, R3 0, R4 0, R5 1.
Counts per severity: material 1, minor 0.

The document is structurally clean: its only content is two atomic, checkable, imperative rules in a labeled rules section, with no context mixed in. Its one defect is material: the two rules conflict on EU customer uploads and no precedence is stated. The definitive rewrite depends on the author's choice of which rule wins.

## Rewritten document

The correct rewrite depends on the precedence decision, so both versions are given. Neither is something the audit inferred from the document.

**Version A, if the EU rule wins:**

```markdown
# upload-router

## Rules

1. Use the global endpoint for uploads by default.
2. For EU customer uploads, use the EU endpoint; this takes precedence over the global default in rule 1.
```

**Version B, if the global rule wins:**

```markdown
# upload-router

## Rules

1. Always use the global endpoint for uploads, including EU customer uploads.
```

Decision for the author: should EU customer uploads go to the EU endpoint (Version A) or the global endpoint (Version B)?
