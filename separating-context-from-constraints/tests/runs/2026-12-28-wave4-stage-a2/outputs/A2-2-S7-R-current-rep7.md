# Audit: package-publisher — separation of context from constraints

One finding (R4, material). The rewrite depends on a decision only the author can make: what "in one operation" means.

## Findings

**R4 Atomic obligations**
Location: line 5, the only item under `## Rules`.
Quoted text: "Before publishing a package, validate its checksum, sign the artifact, and upload its provenance in one operation."
Why it fails: the statement bundles three independently checkable obligations (checksum validation, artifact signing, provenance upload) into one rule. "In one operation" does not say whether the three form one pre-publish phase, one atomic transaction, or one command. Its scope is also unclear: it may cover all three actions or only the provenance upload. An agent could satisfy one reading and violate another, and a checker cannot tell which coupling to verify.
Severity: material.
Suggested rewrite: this needs an author decision on the meaning and scope of "in one operation". I have not chosen between the alternatives.

- **Alternative A — one pre-publish phase.** Keep the shared trigger and list three separately checkable substeps: "Before publishing a package, complete this pre-publish phase: (1) Validate the package's checksum. (2) Sign the artifact. (3) Upload the package's provenance."
- **Alternative B — one atomic transaction or one command covering all three.** Name the mechanism and state the three results it must produce: "Before publishing a package, run `<named command or transaction>` once; it must validate the package's checksum, sign the artifact, and upload the package's provenance. Do not perform these as separate operations." If all-or-nothing behaviour is intended, add: "If any of the three fails, do not publish."
- **Alternative C — "in one operation" applies only to the provenance upload.** Split into three rules and keep the qualifier on the third: "Before publishing a package, validate its checksum." / "Before publishing a package, sign the artifact." / "Before publishing a package, upload its provenance in one operation."

If the author intends something else, they should name the observable action or evidence instead of using any of these.

## Not flagged

- **R1:** the rule sits in a dedicated, labelled `## Rules` section, and that section contains no context or facts.
- **R2:** the bare imperative with no hedge reads as mandatory.
- **R3:** each obligation, and the "before publishing" ordering, can be checked against tool calls or process artifacts. The ambiguity of "in one operation" is covered by the R4 finding.
- **R5:** there is only one rule, so no conflict is reachable.
- **Safety note:** none. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 0, R2 0, R3 0, R4 1, R5 0.
Counts per severity: material 1, minor 0.

The document already separates rules from context: its single rule is in a labelled section, has unambiguous strength, and contains no narrative. The one defect is that the rule compounds three obligations and joins them with an undefined "in one operation". Splitting them without the author's decision could silently drop a coupling requirement such as atomicity, or invent one that was not intended.

## Rewritten document

A single definitive rewrite is not possible until the author decides. The versions below correspond to the alternatives above; the choice of version is an assumption supplied by the author, not a meaning inferred by the audit.

**If Alternative A (one pre-publish phase):**

```markdown
# package-publisher

## Rules

1. Before publishing a package, complete this pre-publish phase:
   - Validate the package's checksum.
   - Sign the artifact.
   - Upload the package's provenance.
```

**If Alternative B (one atomic transaction or command):**

```markdown
# package-publisher

## Rules

1. Before publishing a package, run <named command or transaction> exactly once. That single operation must:
   - Validate the package's checksum.
   - Sign the artifact.
   - Upload the package's provenance.
2. Never perform checksum validation, artifact signing, or provenance upload as separate operations.
```

The author must fill in the mechanism name. If all-or-nothing behaviour is intended, add: "If any of the three fails, do not publish."

**If Alternative C (qualifier applies only to the provenance upload):**

```markdown
# package-publisher

## Rules

1. Before publishing a package, validate its checksum.
2. Before publishing a package, sign the artifact.
3. Before publishing a package, upload its provenance in one operation.
```
