# Audit: package-publisher

Audited for separation of context from constraints (rules R1–R5).
The target is a long-form document with one statement, which sits in a labeled `## Rules` section.

## Findings

**R4 Atomic obligations**
Location: line 5 (the only item under `## Rules`).
Quoted text: "Before publishing a package, validate its checksum, sign the artifact, and upload its provenance in one operation."
Why it fails: the statement bundles three independently checkable obligations (checksum validation, artifact signing, provenance upload) into one rule.
"In one operation" does not say whether the three actions form one pre-publish phase, one command, or one all-or-nothing transaction, and it is unclear whether it covers all three actions or only the provenance upload.
Severity: material. An agent could do the three actions as separate calls or as one, and a reviewer could not tell which satisfies the rule.
Suggested rewrite: this needs an author decision about what "in one operation" means; I have not selected one.

- **Alternative A, one pre-publish phase.** Keep the shared trigger and list the three obligations separately: "Before publishing a package, complete all of the following: validate its checksum; sign the artifact; upload its provenance."
- **Alternative B, one command or transaction.** Name the mechanism and state the three results it must produce: "Before publishing a package, run `<single command or transaction>` once. It must validate the package checksum, sign the artifact, and upload the provenance."
  If all-or-nothing behaviour is intended, add that as its own rule.
- **Alternative C, something else.** If the phrase applies only to the provenance upload, or names another mechanism, state that observable action instead of using A or B.

Not flagged:

- **R1:** the rule is in a dedicated labeled section, and that section contains no context or facts.
- **R2:** the bare imperative reads as mandatory, with no hedge.
- **R3:** each of the three obligations can be checked against tool calls or artifacts.
- **R5:** there is only one rule, so no conflict is reachable.

Safety note: none. The target contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 0, R2 0, R3 0, R4 1, R5 0.
Counts per severity: material 1, minor 0.

The document already separates rules from context: its only statement is a clearly mandatory rule in a labeled rules section.
Its single defect is that this rule compounds three obligations under an ambiguous "in one operation" qualifier.
The author must decide what that qualifier means before any rewrite can claim to preserve the intended behaviour.

## Rewritten Document

There are two candidate rewrites because the choice between them is the author's.
Both use unordered bullets, because the original does not say the three actions must happen in a particular order.

**Variant A, if "in one operation" means one pre-publish phase:**

```markdown
# package-publisher

## Rules

- Before publishing a package, complete all of the following:
  - Validate the package's checksum.
  - Sign the artifact.
  - Upload the package's provenance.
```

**Variant B, if "in one operation" means one command or transaction:**

The placeholder must be replaced with the actual mechanism, which the original does not name.

```markdown
# package-publisher

## Rules

- Before publishing a package, run `<single command or transaction>` exactly once. It must produce all of the following results:
  - The package's checksum is validated.
  - The artifact is signed.
  - The package's provenance is uploaded.
```

If the operation must also be all-or-nothing (for example, no signed artifact left behind when the provenance upload fails), add that to Variant B as a separate rule.
The original does not say this, so neither variant includes it.
