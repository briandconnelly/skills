# Audit: `support-triage` — separation of context from constraints

Line numbers count from the opening `---` of the frontmatter (line 1); `## Rules` is line 8, the rule items are lines 10–23, and the `## Context` sentence is line 27.

## Surfaces

- **Frontmatter description** (line 3) — compact surface. Its single imperative trigger sentence is marked inline. No findings.
- **Body** (lines 6–27) — long-form surface. It has a dedicated `## Rules` section and a separate `## Context` section, so the basic structure is right. The findings are almost all about rule strength inside `## Rules`.

## Findings

**1. R2 Explicit strength**
Location: line 11.
Quoted text: "Generally assign severity before assigning an owner."
Why it fails: "Generally" hedges strength and names no exception, so a reader cannot tell whether assigning an owner first is a violation or an allowed deviation.
Severity: material.
Suggested rewrite: author decision between two non-hedged readings.
- Promoted (mandatory): "Assign severity before assigning an owner."
- Demoted (context): remove it from `## Rules` and state under `## Context`: "Severity is commonly assigned before an owner, but this skill does not require that order."

**2. R2 Explicit strength**
Location: line 13.
Quoted text: "Usually escalate to on-call when a ticket mentions data loss."
Why it fails: "Usually" leaves it open whether escalation is required for a data-loss ticket, and no condition is given for the cases where it is not. This is the highest-stakes rule in the document, and an agent can skip escalation without clearly breaking it.
Severity: material.
Suggested rewrite: author decision.
- Promoted (mandatory): "Escalate to on-call when a ticket mentions data loss."
- Demoted (context): remove it from `## Rules` and state under `## Context`: "Tickets that mention data loss are often escalated to on-call, but this skill does not require it."

**3. R2 Explicit strength** (secondary: R3 Verifiability)
Location: line 15.
Quoted text: "Consider closing tickets with no reporter response after fourteen days."
Why it fails: "Consider" does not say whether closing is required, a default, or merely permitted. Read literally, the obligation is to consider, which no output, tool call or artifact can confirm (R3).
Severity: material.
Suggested rewrite: author decision.
- Promoted (mandatory): "Close tickets with no reporter response after fourteen days."
- Demoted (context): remove it from `## Rules` and state under `## Context`: "Tickets with no reporter response after fourteen days may be closed; this skill does not require it."

**4. R2 Explicit strength**
Location: line 17.
Quoted text: "Tickets from enterprise accounts should normally be triaged first."
Why it fails: "should normally" signals a default but names no override, so a reader cannot tell what is allowed to jump ahead of an enterprise ticket (for example, a non-enterprise ticket mentioning data loss) or whether triaging one out of order is a violation.
Severity: material.
Suggested rewrite: author decision.
- Promoted (mandatory): "Triage tickets from enterprise accounts before all other tickets."
- Default (offered because "should normally" indicates a binding preference is intended): "Triage tickets from enterprise accounts first unless <condition the author must name>."
- Demoted (context): remove it from `## Rules` and state under `## Context`: "Enterprise-account tickets are often triaged first, but this skill does not set a triage order."

**5. R2 Explicit strength**
Location: line 19.
Quoted text: "Ideally the reproduction steps are recorded in the ticket itself rather than in a linked document."
Why it fails: this is a passive description of an ideal state, with no actor and no directive verb. A reader cannot tell whether putting the steps in a linked document is a violation or just a less-than-ideal outcome.
Severity: material.
Suggested rewrite: author decision.
- Promoted (mandatory): "Record the reproduction steps in the ticket itself, not in a linked document."
- Default (offered because "ideally … rather than" indicates a preference is intended): "Prefer recording the reproduction steps in the ticket itself; use a linked document only when <condition the author must name>."
- Demoted (context): remove it from `## Rules` and state under `## Context`: "Reproduction steps are easier to find when recorded in the ticket itself, but this skill does not require it."

**6. R2 Explicit strength**
Location: line 21.
Quoted text: "Aim to keep the triage note under a paragraph."
Why it fails: "Aim to" leaves it unclear whether one paragraph is a hard limit or a soft target, so a two-paragraph note cannot be judged as a violation or not.
Severity: material.
Suggested rewrite: author decision.
- Promoted (mandatory): "Keep the triage note to one paragraph or less."
- Default (offered because "aim to" indicates a target is intended): "Keep the triage note to one paragraph or less unless <condition the author must name>."
- Demoted (context): remove it from `## Rules` and state under `## Context`: "Triage notes are usually no longer than a paragraph, but this skill sets no length limit."

**7. R2 Explicit strength** (secondary: R1 Distinguishability)
Location: line 22.
Quoted text: "Duplicate tickets are typically closed in favor of the older one."
Why it fails: this is a declarative description of what typically happens, not a directive. It may be a rule (close the newer duplicate) or an observation about practice. If it is an observation, it cannot fail and is context sitting in the rule section (R1).
Severity: material.
Suggested rewrite: author decision.
- Promoted (mandatory): "Close a duplicate ticket in favor of the older ticket."
- Demoted (context): move it unchanged to `## Context`, optionally adding "this skill does not require it."

**8. R1 Distinguishability**
Location: line 20.
Quoted text: "Feel free to reassign a ticket if it lands in the wrong queue."
Why it fails: this is a clear permission, not an obligation. No behavior violates it, so it is a rule that cannot fail. It is a load-bearing fact about what the agent is authorized to do, and it sits in the rule section.
Severity: minor. The meaning is clear; only the placement is off.
Suggested rewrite: move it out of `## Rules` into a `## Permissions` or `## Context` section, keeping the meaning: "A ticket that lands in the wrong queue may be reassigned." Do not turn it into "Reassign …" unless the author intends an obligation; the current wording does not say so.

## Not flagged

- Line 10, "Acknowledge every ticket within one business day." Mandatory, atomic, and checkable against ticket timestamps.
- Line 12, "Try to reproduce the reported behavior before asking the reporter for more detail." Here "try" is the action, not a strength hedge: reproduction can fail through no fault of the agent, so the obligation is to attempt it before asking. That attempt and its order are checkable in the ticket record. This is a judgment call; if the author meant the attempt to be optional, the item belongs with findings 1–7.
- Line 14, "It is preferable to link the ticket to an existing issue rather than opening a new one." An explicit preference between two actions, which is a default and therefore a binding rule. Its override is self-evident: there is no existing issue to link.
- Line 16, "Where possible, tag the affected component." A conditional mandatory rule. Whether a component could be identified is a checkable state, unlike "when appropriate."
- Line 18, "Avoid promising a fix date in the first reply." An imperative prohibition, checkable against the first reply. "Never promise …" would be crisper, but the strength is not ambiguous.
- Line 23, "Never share another customer's ticket contents with a reporter." Mandatory and checkable.
- Line 27, the first-response-time history. Discretionary rationale, correctly placed under `## Context`.
- R4: no item bundles independently checkable obligations. Line 11 is a single ordering constraint.
- R5: no two rules prescribe incompatible outcomes for the same decision. Enterprise-first ordering (line 17) and data-loss escalation (line 13) govern different decisions; the open question about what overrides enterprise-first is covered in finding 4.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 2, R2 7, R3 1, R4 0, R5 0.
Counts per severity: material 7, minor 1.
There are eight findings. Two carry a secondary rule id (finding 3 adds R3, finding 7 adds R1), so the per-rule total is ten.

The document's structure is sound: rules sit in a labeled section, the one piece of background sits under `## Context`, and no rule is buried in prose. The weakness is rule strength. Seven of the fourteen items use a hedge ("generally", "usually", "consider", "should normally", "ideally", "aim to", "typically") that leaves a reader unable to tell whether the item binds, and none names the condition under which deviation is allowed. Each needs an author decision between a mandatory rule, a default with a named override, or nonbinding context moved out of `## Rules`; the data-loss escalation item (finding 2) matters most. One further item is a permission that belongs outside the rule section. The remaining six items — two mandatory rules, a prohibition, a conditional rule, a clear preference, and an attempt-first ordering rule — are clear and checkable as written.
