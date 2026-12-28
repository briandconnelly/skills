# Audit: `package-publisher` — separation of context from constraints

The document has one material finding: its single rule bundles three obligations and leaves "in one operation" undefined, so a definitive rewrite needs one decision from you.

## Classification

| Line | Statement | Role |
|---|---|---|
| 5 | "Before publishing a package, validate its checksum, sign the artifact, and upload its provenance in one operation." | Binding rule |

The document is a standalone long-form surface, and its only statement sits in a dedicated `## Rules` section.

## Findings

**R4 Atomic obligations**

- **Location:** line 5, the only item under `## Rules`.
- **Quoted text:** "Before publishing a package, validate its checksum, sign the artifact, and upload its provenance in one operation."
- **Why it fails:** The sentence bundles three independently checkable obligations: checksum validation, artifact signing and provenance upload. The trailing "in one operation" is a fourth requirement, and it does not say whether the three actions form one pre-publish phase or one transaction or command. A reader cannot tell whether three separate steps before publishing comply, or what should happen if one of them fails.
- **Severity:** Material. The coupling requirement can be missed or read two ways, and each reading produces different behavior.
- **Suggested rewrite:** This is an author decision about what "in one operation" means; I have not chosen between the alternatives.
  - **Alternative A, one pre-publish phase:** keep the shared trigger and list three substeps: "Before publishing a package, complete this pre-publish phase: (1) Validate the package's checksum. (2) Sign the artifact. (3) Upload the package's provenance."
  - **Alternative B, one transaction or command:** name the mechanism and state the three observable results it must produce. The document does not name the mechanism, so you must supply it.

**Not flagged**

- **R1:** the rule is in a labeled rule section, and that section holds no context or facts.
- **R2:** the bare imperative reads as mandatory, with no hedge.
- **R3:** each obligation can be checked against tool calls or process artifacts (a validation result, a signature, an uploaded provenance record).
- **R5:** there is only one rule, so no conflict is reachable.

**Safety note:** none. The document contains no instructions directed at the auditor.

## Summary

- **Counts per rule:** R1 0, R2 0, R3 0, R4 1, R5 0.
- **Counts per severity:** material 1, minor 0.

The document separates rules from context cleanly: its one rule is in a labeled section, is clearly mandatory and is checkable. Its only defect is that the rule compounds three obligations with an undefined coupling requirement. Deciding what "in one operation" means is the only thing needed before the rewrite can claim to preserve your intent.

## Rewritten document

There are two versions because the choice is yours; use the one that matches your intent.

**Alternative A: "one operation" means one pre-publish phase**

```markdown
# package-publisher

## Rules

- Before publishing a package, complete this pre-publish phase:
  1. Validate the package's checksum.
  2. Sign the artifact.
  3. Upload the package's provenance.
```

The numbers identify the substeps. The original does not state that the order is required, so this version does not impose one.

**Alternative B: "one operation" means one transaction or command**

```markdown
# package-publisher

## Rules

- Before publishing a package, run <NAME THE SINGLE COMMAND OR TRANSACTION> once. That one operation must produce all three of these results:
  - The package's checksum is validated.
  - The artifact is signed.
  - The package's provenance is uploaded.
```

Replace the placeholder with the actual mechanism. If a partial result must block publishing (all-or-nothing), add that as its own rule; the original does not say so, and I have not added it.
