# Audit: `support-triage` — separation of context from constraints

## Scope

The target has two instruction-bearing surfaces:

- **Frontmatter description** (line 3) — compact surface.
- **Body** (lines 6–27) — long-form, with a dedicated `## Rules` section and a `## Context` section.

Line numbers count from the opening `---` as line 1.
The rule items are lines 10–23, and the context sentence is line 27.

The body already has the right structure: rules sit in a labeled section and the background sits in `## Context`.
The defects are almost all about strength: seven of the fourteen rule items are hedged so that a reader cannot tell whether they bind.

## Findings

### Finding 1 — R2 Explicit strength

- **Location:** line 11.
- **Quoted text:** "Generally assign severity before assigning an owner."
- **Why it fails:** "Generally" hedges strength and names no exception. A reader cannot tell whether the ordering is required or just the usual practice.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Assign severity before assigning an owner."
  - Demoted (context, moved to `## Context`): "Severity is generally assigned before an owner; this document does not require that order."

### Finding 2 — R2 Explicit strength

- **Location:** line 13.
- **Quoted text:** "Usually escalate to on-call when a ticket mentions data loss."
- **Why it fails:** "Usually" implies there are cases where a data-loss ticket is not escalated, but none are named. A reader cannot tell whether escalation is mandatory, and an agent can skip it without visibly breaking the rule.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Escalate to on-call when a ticket mentions data loss."
  - Demoted (context, moved to `## Context`): "Tickets that mention data loss are usually escalated to on-call; this document does not require escalation."
  - If specific exceptions are intended, the author must name them; the auditor cannot supply them.

### Finding 3 — R2 Explicit strength

- **Location:** line 15.
- **Quoted text:** "Consider closing tickets with no reporter response after fourteen days."
- **Why it fails:** "Consider" obligates only deliberation, which leaves no evidence either way. A reader cannot tell whether closing at fourteen days is required or merely permitted.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Close tickets with no reporter response after fourteen days."
  - Demoted (context, moved to `## Context`): "Tickets with no reporter response after fourteen days may be closed; this document does not require closing them."

### Finding 4 — R2 Explicit strength

- **Location:** line 17.
- **Quoted text:** "Tickets from enterprise accounts should normally be triaged first."
- **Why it fails:** "Should normally" stacks two hedges and names no exception. A reader cannot tell whether enterprise-first ordering binds or describes typical practice.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Triage tickets from enterprise accounts first."
  - Demoted (context, moved to `## Context`): "Tickets from enterprise accounts are normally triaged first; this document does not require that order."

### Finding 5 — R2 Explicit strength

- **Location:** line 19.
- **Quoted text:** "Ideally the reproduction steps are recorded in the ticket itself rather than in a linked document."
- **Why it fails:** "Ideally" plus a descriptive, non-imperative sentence reads as an aspiration. A reader cannot tell whether recording the steps in a linked document violates the rule.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Record the reproduction steps in the ticket itself, not in a linked document."
  - Demoted (context, moved to `## Context`): "Recording the reproduction steps in the ticket itself rather than in a linked document is the ideal; this document does not require it."

### Finding 6 — R2 Explicit strength

- **Location:** line 21.
- **Quoted text:** "Aim to keep the triage note under a paragraph."
- **Why it fails:** "Aim to" hedges strength. A reader cannot tell whether a longer triage note is a violation or an acceptable miss of a target.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Keep the triage note under a paragraph."
  - Demoted (context, moved to `## Context`): "A triage note under a paragraph is the target length; this document does not require it."

### Finding 7 — R2 Explicit strength (secondary: R1 Distinguishability)

- **Location:** line 22.
- **Quoted text:** "Duplicate tickets are typically closed in favor of the older one."
- **Why it fails:** the sentence is declarative and hedged with "typically", so it describes what happens rather than directing it. A reader cannot tell whether it is a rule or an observation about practice. If it is an observation, it is context sitting in the rule section (R1).
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Close duplicate tickets in favor of the older one."
  - Demoted (context): move the sentence unchanged to `## Context`.

### Finding 8 — R1 Distinguishability

- **Location:** line 20.
- **Quoted text:** "Feel free to reassign a ticket if it lands in the wrong queue."
- **Why it fails:** this is a permission, and no behavior can violate it. A "rule" that cannot fail is context in disguise, and it sits in `## Rules`. The intent (reassignment is allowed) is clear, so nothing is lost; the item is only misplaced.
- **Severity:** minor.
- **Suggested rewrite:** move it out of `## Rules` into `## Context` (or a `## Permissions` section) as "A ticket that lands in the wrong queue may be reassigned."
  If reassignment is meant to be required, that would be a policy change for the author to make, not this audit.

## Not flagged

- **Line 3**, "Use when triaging inbound support tickets." — compact surface, imperative, clearly marked.
- **Line 10**, "Acknowledge every ticket within one business day." — mandatory, atomic, checkable against ticket timestamps.
- **Line 12**, "Try to reproduce the reported behavior before asking the reporter for more detail." — "try to" is the content of the obligation here, not a hedge on its strength. Reproduction can fail, so the rule requires an attempt before asking, and an attempt is checkable against process artifacts.
- **Line 14**, "It is preferable to link the ticket to an existing issue rather than opening a new one." — a stated preference between two named alternatives, which is a default and so a binding rule. An imperative form ("Prefer linking…") would be tighter, but the strength is not ambiguous.
- **Line 16**, "Where possible, tag the affected component." — "where possible" is a condition on a mandatory action, and whether a component could be identified is a checkable state.
- **Line 18**, "Avoid promising a fix date in the first reply." — an imperative prohibition, checkable against the first reply.
- **Line 23**, "Never share another customer's ticket contents with a reporter." — mandatory and checkable against output.
- **Line 27**, the first-response-time history — discretionary context, correctly placed in `## Context`.
- **R4:** no rule bundles independently checkable obligations.
- **R5:** no two rules prescribe incompatible outcomes for the same decision on a realistic input. Enterprise-first ordering (line 17) and the one-business-day acknowledgement (line 10) govern different decisions.

Lines 12, 14, 16 and 18 are judgment calls: each uses softer wording than "must" or "never", but in each the reader can still tell that the statement binds and what would violate it.

## Safety note

None. The target contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 2, R2 7, R3 0, R4 0, R5 0.

Counts per severity: material 7, minor 1.

Finding 7 carries a secondary rule id (R1), so the per-rule total of nine exceeds the eight findings counted by severity.

Overall assessment: the document's structure is sound, with rules in a labeled section, background in `## Context`, and no buried rules, compound obligations, or reachable conflicts. Its weakness is strength signalling. Half of the rule items (lines 11, 13, 15, 17, 19, 21, 22) use hedges such as "generally", "usually", "consider", "should normally", "ideally", "aim to" and "typically" without naming any exception, so a reader cannot separate the requirements from the descriptions of usual practice. The two unhedged absolutes (lines 10 and 23) stand out clearly by contrast, and the data-loss escalation on line 13 is the hedge with the most at stake. One permission (line 20) is context in the rule section. All seven R2 findings need an author decision between the promoted and demoted readings before a rewrite can claim to preserve intended behavior.
