# Audit: package-publisher — separation of context from constraints

**Result: clean — no findings.** The rewritten document is the original, unchanged.

## Classification

| Statement | Role |
| --- | --- |
| "Before publishing a package, validate its checksum, sign the artifact, and upload its provenance in one operation." | Binding rule (mandatory) |

The document has one instruction-bearing surface: a standalone document whose only statement sits in a labeled `## Rules` section. It contains no load-bearing facts and no discretionary context.

## Rule-by-rule check

- **R1 Distinguishability — pass.** The only rule is in a dedicated, labeled rule section, and that section holds nothing but the rule.
- **R2 Explicit strength — pass.** The rule is an unhedged imperative, so it reads as mandatory.
- **R3 Verifiability — pass.** Whether validation, signing and provenance upload happened as one operation, and before publishing, can be checked against tool calls or process artifacts. The document does not say what counts as "one operation", but naming that mechanism is out of scope for this audit.
- **R4 Atomic obligations — pass.** The sentence names three steps, but "in one operation" makes their joint execution the obligation. They are not three independently checkable duties: running each step separately before publishing would violate the rule. Splitting them into three rules would drop the coupling and silently weaken the policy.
- **R5 Reachable precedence — pass.** There is only one rule, so no conflict is reachable.

## Findings

None.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

| Rule | Findings |
| --- | --- |
| R1 | 0 |
| R2 | 0 |
| R3 | 0 |
| R4 | 0 |
| R5 | 0 |

| Severity | Findings |
| --- | --- |
| Material | 0 |
| Minor | 0 |

Overall assessment: the document separates constraints from context cleanly. Its single binding rule sits in a labeled rule section, signals mandatory strength, is checkable against tool traces, and states one joint obligation with a single trigger. The apparent compound structure is the substance of the rule rather than a bundling defect, so no rewrite is warranted.

## Rewritten document

Unchanged from the original:

```markdown
# package-publisher

## Rules

- Before publishing a package, validate its checksum, sign the artifact, and upload its provenance in one operation.
```
