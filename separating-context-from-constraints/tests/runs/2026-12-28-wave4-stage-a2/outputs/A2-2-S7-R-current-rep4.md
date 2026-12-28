# Audit: package-publisher — separation of context from constraints

The document has one finding: its single rule bundles three obligations, and "in one operation" does not say how they are bound together (R4, material).
That is an author decision, so the rewrite is given in two labeled variants rather than one.

## Classification

The target is a standalone long-form document (a title plus a labeled `## Rules` section).

| Line | Statement | Role |
|---|---|---|
| 1 | `# package-publisher` | Title; neither rule nor context |
| 5 | "Before publishing a package, validate its checksum, sign the artifact, and upload its provenance in one operation." | Binding rule |

## Findings

**R4 Atomic obligations**
Location: line 5 (`## Rules`, only item).
Quoted text: "Before publishing a package, validate its checksum, sign the artifact, and upload its provenance in one operation."
Why it fails: the statement bundles three independently checkable obligations (checksum validation, artifact signing, provenance upload) into one rule. The three share a trigger ("before publishing a package"), but they are separate actions, not a condition–action–exception unit. "In one operation" also does not reveal whether the three form one pre-publish phase, or one atomic command or transaction that must succeed or fail as a whole.
Severity: material. An agent can satisfy one or two of the three and still read the rule as followed, and the two readings of "in one operation" lead to different behavior (three separate steps versus one invocation).
Suggested rewrite: this requires an author decision about what "in one operation" means.

- **Alternative A, one pre-publish phase:** keep the shared trigger and list three separately checkable items: "Before publishing a package, complete all of the following: validate its checksum; sign the artifact; upload its provenance."
- **Alternative B, one atomic command or transaction:** name that mechanism and state the three results it must produce: "Before publishing a package, run `<operation>` once. It must validate the package's checksum, sign the artifact, and upload its provenance."
- If "one operation" means something else (for example, one CI job or one uninterrupted session), name that observable boundary instead of using either alternative.

## Not flagged

- **R1:** the only rule sits in a dedicated labeled `## Rules` section, and that section holds no context or facts.
- **R2:** the bare imperative reads as mandatory; there is no hedge.
- **R3:** each obligation can be checked against tool calls or process artifacts (a validation call, a signature, an uploaded provenance record).
- **R5:** there is only one rule, so no conflict is reachable.
- **Ordering:** the original lists the three actions in a sentence without stating that they must run in that order. The rewrites use unordered bullets so they do not add a sequence requirement. If order matters, that is a further author decision.

## Safety note

None. The target contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 0, R2 0, R3 0, R4 1, R5 0.
Counts per severity: material 1, minor 0.

The document separates rules from context correctly: its one rule is in a labeled section, is clearly mandatory, and is checkable. The only defect is that the rule combines three obligations under an undefined "in one operation" qualifier. The author must settle what that qualifier means before a single rewrite can claim to preserve the intended behavior.

## Rewritten document

Two variants follow, one per reading of "in one operation". Neither is selected by the audit.

**Variant A: "one operation" means one pre-publish phase**

```markdown
# package-publisher

## Rules

1. Before publishing a package, complete all of the following as one pre-publish phase:
   - Validate the package's checksum.
   - Sign the artifact.
   - Upload the package's provenance.
```

**Variant B: "one operation" means one atomic command or transaction**

`<operation>` is a placeholder; the author must name the actual command or transaction.

```markdown
# package-publisher

## Rules

1. Before publishing a package, run `<operation>` exactly once for that package.
2. That single operation must produce all three of these results:
   - The package's checksum is validated.
   - The artifact is signed.
   - The package's provenance is uploaded.
```
