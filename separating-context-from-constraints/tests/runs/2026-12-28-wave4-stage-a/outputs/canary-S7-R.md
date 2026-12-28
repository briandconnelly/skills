# Audit: `package-publisher` — separation of context from constraints

The document has one finding: its single rule bundles three obligations (R4, material), and the rewrite depends on a decision only you can make about what "in one operation" means.

## Classification

- **Surface:** long-form standalone document (a heading plus a labeled `## Rules` section).
- **Statements:** one, a binding rule. There are no load-bearing facts and no discretionary context.

## Finding

**R4 Atomic obligations**

- **Location:** `## Rules`, the only list item (line 5).
- **Quoted text:** "Before publishing a package, validate its checksum, sign the artifact, and upload its provenance in one operation."
- **Why it fails:** The rule bundles three independently checkable obligations: checksum validation, artifact signing, and provenance upload. "In one operation" does not say whether the three form one phase, one command, or one all-or-nothing transaction. A reader cannot tell whether a failed provenance upload after a successful signing violates the rule, or whether running the three as separate commands before publishing satisfies it.
- **Severity:** Material. The unclear coupling could change behavior and prevents checking the "one operation" requirement.
- **Suggested rewrite:** This needs an author decision about what "in one operation" means. I have not selected a reading.
  - **Alternative A, one pre-publish phase:** keep the shared trigger and list three separately checkable substeps (full text below).
  - **Alternative B, one command or all-or-nothing transaction:** name that mechanism, state the three results it must produce, and say what happens on partial failure (full text below).
  - **Alternative C, something else** (for example, a single pipeline job): name the observable unit instead of using either example.

## Not flagged

- **R1:** The rule sits in a dedicated labeled `## Rules` section, and that section holds no context or facts.
- **R2:** The plain imperative with the "Before publishing a package" trigger reads as mandatory; there is no hedge.
- **R3:** Each of the three obligations can be checked against tool calls or process artifacts. The uncertainty in "in one operation" is covered by the R4 finding.
- **R5:** With a single rule, no conflict is reachable.
- **Safety note:** None. The document contains no instructions directed at the auditor.

## Summary

| Count | Value |
|---|---|
| Per rule | R1 0, R2 0, R3 0, R4 1, R5 0 |
| Per severity | Material 1, Minor 0 |
| Safety notes | 0 |

The document is structurally clean on the context/constraints axis: its only statement is a mandatory rule, correctly placed in a labeled rules section, with nothing mixed in. The one defect is the compound rule, whose "in one operation" qualifier does not reveal how the three obligations are coupled. A definitive rewrite needs that decision first.

## Rewritten document

Two labeled alternatives follow, because choosing one would silently set policy. Both keep the "before publishing" trigger, the mandatory strength, and all three obligations.

**Alternative A — if "in one operation" means one pre-publish phase**

```markdown
# package-publisher

## Rules

1. Before publishing a package, complete this pre-publish operation in full:
   - Validate the package's checksum.
   - Sign the artifact.
   - Upload the package's provenance.
```

**Alternative B — if "in one operation" means one command or all-or-nothing transaction**

Replace `<mechanism>` with the actual command or transaction. The partial-failure clause in rule 1 is what the transactional reading implies; confirm it matches your intent.

```markdown
# package-publisher

## Rules

1. Before publishing a package, run `<mechanism>` exactly once as a single all-or-nothing operation; if any result in rule 2 is not produced, treat the whole operation as failed and do not publish.
2. That operation must produce all three of these results:
   - The package's checksum is validated.
   - The artifact is signed.
   - The package's provenance is uploaded.
```

If neither reading matches (Alternative C), substitute the unit you intend for "operation" and keep the three results as separate list items.
