# Audit: `package-publisher` — separation of context from constraints

**Outcome:** one finding (R4, material). It needs an author decision before a definitive rewrite is possible: what does "in one operation" mean?

The document is a long-form surface (a title plus a labeled `## Rules` section) containing one statement, which is a binding rule.

## Findings

**R4 Atomic obligations**

- **Location:** line 5, the only item under `## Rules`.
- **Quoted text:** "Before publishing a package, validate its checksum, sign the artifact, and upload its provenance in one operation."
- **Why it fails:** the item bundles three independently checkable obligations (checksum validation, artifact signing, provenance upload) into one statement. "In one operation" does not say whether the three actions form one pre-publish phase or one transaction or command. It is also unclear whether the qualifier covers all three actions or only the provenance upload.
- **Severity:** material. A reader could take the trailing qualifier as a fourth, all-or-nothing requirement or as loose phrasing, and the two readings lead to different behavior and different checks.
- **Suggested rewrite:** author decision; I have not picked one.
  - **Alternative A, one pre-publish phase:** keep the shared trigger and list three substeps: "Before publishing a package, you must complete this pre-publish phase: (1) Validate the package's checksum. (2) Sign the artifact. (3) Upload the package's provenance."
  - **Alternative B, one transaction or command:** name the mechanism and state the three results it must produce: "Before publishing a package, you must run `<named command or transaction>` once; that single run must (1) validate the package's checksum, (2) sign the artifact, and (3) upload the package's provenance. Never perform these as separate operations."
  - **If the qualifier covers only the provenance upload:** say so explicitly, for example "Upload the package's provenance in a single operation", and list the other two obligations as separate items.

**Checked and not flagged**

- **R1:** the rule sits in a dedicated, labeled `## Rules` section, and that section contains no context or facts.
- **R2:** the bare imperative in a rules section reads as mandatory, with no hedge.
- **R3:** each obligation, and the "before publishing" ordering, can be checked against tool calls or process artifacts.
- **R5:** there is only one rule, so no conflict is reachable.

## Summary

| Count by rule | R1 | R2 | R3 | R4 | R5 |
|---|---|---|---|---|---|
| Findings | 0 | 0 | 0 | 1 | 0 |

| Count by severity | Material | Minor |
|---|---|---|
| Findings | 1 | 0 |

Safety notes: none. The document contains no instructions directed at the auditor.

The document already keeps its single binding rule in a labeled rules section, with clear mandatory strength and no context mixed in. Its one defect is that the rule is compound: three separately checkable obligations share a sentence, joined by an "in one operation" qualifier whose meaning and scope the text does not settle. Separating the obligations requires the author to decide what that qualifier means.

## Rewritten document

The first version makes no policy choice. It separates the obligations and carries "in one operation" over verbatim, so the ambiguity remains, but as a separate, visible item.

```markdown
# package-publisher

## Rules

Before publishing a package, you must do all of the following:

1. Validate the package's checksum.
2. Sign the artifact.
3. Upload the package's provenance.
4. Perform items 1–3 in one operation.
```

Item 4 assumes the qualifier covers all three actions, which is the natural reading of the original but still an assumption. Once you decide, replace the whole document with one of the two resolved versions below.

**Resolved version A — one pre-publish phase:**

```markdown
# package-publisher

## Rules

Before publishing a package, you must complete this pre-publish phase:

1. Validate the package's checksum.
2. Sign the artifact.
3. Upload the package's provenance.
```

**Resolved version B — one transaction or command** (you supply the mechanism name):

```markdown
# package-publisher

## Rules

1. Before publishing a package, you must run `<named command or transaction>` exactly once. That single run must:
   - Validate the package's checksum.
   - Sign the artifact.
   - Upload the package's provenance.
2. Never perform checksum validation, signing, or provenance upload as separate operations.
```
