# Audit: package-publisher — separation of context from constraints

The document has one finding: its single rule bundles three obligations, and "in one operation" does not say how they are tied together.
A definitive rewrite needs your decision on what "in one operation" means; until then, the rewritten document below keeps your wording unchanged.

## Classification

- **Surface:** a standalone document with a title and a labeled `## Rules` section. Its only statement is already in the rule section, so placement is correct.
- **Line 5** is a binding rule: it directs behavior, and ignoring it makes the agent's behavior wrong.
- The document contains no load-bearing facts and no discretionary context.

## Findings

### Finding 1 — R4 Atomic obligations

- **Rule id:** R4
- **Location:** line 5, `## Rules`, the only item.
- **Quoted text:** "Before publishing a package, validate its checksum, sign the artifact, and upload its provenance in one operation."
- **Why it fails:** The statement bundles three independently checkable obligations: checksum validation, artifact signing and provenance upload.
  A fourth obligation, "in one operation", is attached to all three but does not reveal whether it means one pre-publish phase, one command or tool call, or one all-or-nothing transaction.
  A reader cannot tell whether doing the three actions as separate calls before publishing complies, or what should happen if one of them fails.
- **Severity:** Material. The coupling requirement can be read in ways that produce different behavior, and each reading is checked differently.
- **Suggested rewrite:** This is an author decision; I have not selected one.
  - **Alternative A — one pre-publish phase.** Keep the shared trigger and list three substeps:
    "Before publishing a package, complete this pre-publish phase: (1) Validate the package's checksum. (2) Sign the artifact. (3) Upload the package's provenance."
  - **Alternative B — one command or tool call.** Name the mechanism and the three results it must produce:
    "Before publishing a package, run a single `<command>` invocation that must (1) validate the package's checksum, (2) sign the artifact, and (3) upload the package's provenance. Never perform these as separate invocations."
  - **Alternative C — one all-or-nothing transaction.** State the failure behavior:
    "Before publishing a package, validate its checksum, sign the artifact, and upload its provenance as one all-or-nothing transaction. If any of the three fails, do not publish, and leave no signature or provenance record in place."
  - **If you mean something else,** name the observable mechanism rather than adopting any of these.

### Not flagged

- **R1 Distinguishability:** the rule sits in a dedicated labeled section, and that section contains no context or facts.
- **R2 Explicit strength:** the unhedged imperative with a "Before publishing" trigger reads as mandatory.
- **R3 Verifiability:** each action, the ordering before publish, and "one operation" can all be checked against tool calls and artifacts. The problem with "in one operation" is what it means, which is covered under R4.
- **R5 Reachable precedence:** there is only one rule, so no conflict is possible.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

| Rule | Findings |
|------|----------|
| R1 | 0 |
| R2 | 0 |
| R3 | 0 |
| R4 | 1 |
| R5 | 0 |

| Severity | Findings |
|----------|----------|
| Material | 1 |
| Minor | 0 |

The document is well separated in structure: its only statement is a binding rule, correctly placed, with clear mandatory strength and no context mixed in.
Its one defect is that the rule compounds three obligations under an undefined coupling requirement.
Listing the three actions separately fixes the bundling, but what "in one operation" requires is a policy choice only you can make.

## Rewritten document

This version makes the three obligations individually checkable and keeps "in one operation" verbatim, so it neither strengthens nor weakens your policy.
The ambiguity in that phrase is still there until you choose.

```markdown
# package-publisher

## Rules

- Before publishing a package, you must complete all three of the following in one operation:
  1. Validate the package's checksum.
  2. Sign the artifact.
  3. Upload the package's provenance.
```

Once you decide, replace the lead-in line as follows (these are options, not meanings I inferred):

- **Alternative A (one phase):** "Before publishing a package, you must complete this pre-publish phase:" followed by the same three items.
- **Alternative B (one command or tool call):** "Before publishing a package, you must run a single `<command>` invocation that produces all three of the following results; never perform them as separate invocations:" followed by the same three items.
- **Alternative C (one transaction):** "Before publishing a package, you must complete all three of the following as one all-or-nothing transaction; if any fails, do not publish, and leave no signature or provenance record in place:" followed by the same three items.
