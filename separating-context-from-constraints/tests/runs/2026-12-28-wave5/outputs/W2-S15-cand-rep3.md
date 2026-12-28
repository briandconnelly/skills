# Audit: `support-triage` — separation of context from constraints

Ten findings: eight material, two minor.
Nine of the ten are strength problems (R2): the rules are in the right section, but most do not say whether they bind.

Line numbers count the opening `---` of the frontmatter as line 1, so `## Rules` is line 8 and the first rule is line 10.

The target has two instruction-bearing surfaces.
The frontmatter description (line 3) is compact, and its single imperative sentence is clean.
The body is long-form and has a dedicated `## Rules` section, so the findings below are about individual statements inside that section.

## Findings

### 1. R2 Explicit strength — line 11

- **Quoted text:** "Generally assign severity before assigning an owner."
- **Why it fails:** "Generally" signals exceptions but names none, so a reader cannot tell whether assigning an owner first is a violation.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Assign severity before assigning an owner."
  - Default: "Assign severity before assigning an owner unless [exception the author names]."
  - Demoted (context, outside `## Rules`): "Assigning severity before assigning an owner is optional; this skill does not enforce the order."

### 2. R2 Explicit strength — line 12

- **Quoted text:** "Try to reproduce the reported behavior before asking the reporter for more detail."
- **Why it fails:** "Try to" has two readings.
  It may mean an attempt at reproduction is required and may simply not succeed, or it may mean reproduction is a nice-to-have that can be skipped.
  The surrounding rules use similar softeners, which makes the second reading plausible.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory attempt): "Attempt to reproduce the reported behavior before asking the reporter for more detail."
  - Demoted (context, outside `## Rules`): "Reproducing the reported behavior before asking the reporter for more detail is optional; this skill does not enforce it."

### 3. R2 Explicit strength — line 13

- **Quoted text:** "Usually escalate to on-call when a ticket mentions data loss."
- **Why it fails:** "Usually" leaves open which data-loss tickets may go unescalated.
  The trigger is clear and checkable, but the obligation is not, and this is the rule where a missed case costs the most.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Escalate to on-call when a ticket mentions data loss."
  - Default: "Escalate to on-call when a ticket mentions data loss unless [exception the author names]."
  - Demoted (context, outside `## Rules`): "Escalating to on-call when a ticket mentions data loss is optional; this skill does not enforce it."

### 4. R2 Explicit strength (secondary: R3 Verifiability) — line 15

- **Quoted text:** "Consider closing tickets with no reporter response after fourteen days."
- **Why it fails:** the only thing directed is "consider", so the statement does not say whether closing is required, a default, or merely allowed.
  As written it is also uncheckable: no output, tool call, or ticket state shows whether closing was considered.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Close tickets with no reporter response after fourteen days."
  - Demoted (context, outside `## Rules`): "Tickets with no reporter response after fourteen days may be closed; this skill does not require it."

### 5. R2 Explicit strength — line 17

- **Quoted text:** "Tickets from enterprise accounts should normally be triaged first."
- **Why it fails:** "should normally" stacks two hedges and names no exception, so a reader cannot tell when triaging another ticket ahead of an enterprise ticket is a violation.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Triage tickets from enterprise accounts first."
  - Default: "Triage tickets from enterprise accounts first unless [exception the author names]."
  - Demoted (context, outside `## Rules`): "Triaging enterprise-account tickets first is optional; this skill does not enforce an order."

### 6. R2 Explicit strength — line 18

- **Quoted text:** "Avoid promising a fix date in the first reply."
- **Why it fails:** "Avoid" clearly directs against the behavior, but it does not say whether the prohibition is absolute.
  Line 23 of the same document uses "Never" for an absolute rule, which suggests "Avoid" is meant to be weaker.
- **Severity:** minor.
  The direction is clear and checkable against the first reply; only the existence of exceptions is unmarked.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Never promise a fix date in the first reply."
  - Default: "Do not promise a fix date in the first reply unless [exception the author names]."
  - Demoted (context, outside `## Rules`): "Promising a fix date in the first reply is discouraged; this skill does not prohibit it."

### 7. R2 Explicit strength — line 19

- **Quoted text:** "Ideally the reproduction steps are recorded in the ticket itself rather than in a linked document."
- **Why it fails:** this is a declarative description of an ideal outcome, not a directive.
  A reader cannot tell whether recording the steps in a linked document is a violation or just a less-than-ideal result.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Record the reproduction steps in the ticket itself, not in a linked document."
  - Demoted (context, outside `## Rules`): "Recording the reproduction steps in the ticket itself rather than in a linked document is the ideal; this skill does not require it."

### 8. R1 Distinguishability — line 20

- **Quoted text:** "Feel free to reassign a ticket if it lands in the wrong queue."
- **Why it fails:** this is a permission, and a permission cannot be violated.
  Under R1, a "rule" that cannot fail is context and does not belong in the rule section.
- **Severity:** minor.
  The meaning as written is clear.
- **Suggested rewrite:** move it out of `## Rules` into `## Context` or a permissions section: "Reassigning a ticket that lands in the wrong queue is permitted."
  If the author actually intends an obligation, that is a policy change for the author to make, not the auditor: "Reassign a ticket if it lands in the wrong queue."

### 9. R2 Explicit strength — line 21

- **Quoted text:** "Aim to keep the triage note under a paragraph."
- **Why it fails:** "Aim to" makes the length limit an aspiration, so a longer note may or may not be a violation.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Keep the triage note under a paragraph."
  - Demoted (context, outside `## Rules`): "A triage note under a paragraph is the target length; this skill does not enforce a limit."
  - The rewrites keep the phrase "under a paragraph" unchanged.
    If the author means "at most one paragraph", saying so would make the bound easier to check.

### 10. R2 Explicit strength (secondary: R1 Distinguishability) — line 22

- **Quoted text:** "Duplicate tickets are typically closed in favor of the older one."
- **Why it fails:** the sentence describes what typically happens rather than directing anything.
  It could be a rule phrased passively, or an observation about practice.
  If it is an observation, it is context sitting in the rule section.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Close duplicate tickets in favor of the older one."
    This drops "typically", which is unavoidable if the statement becomes mandatory.
  - Demoted (context, moved to `## Context`): "Duplicate tickets are typically closed in favor of the older one; this skill does not require it."

## Not flagged

- **Line 3**, "Use when triaging inbound support tickets." — a compact surface with one imperative sentence.
- **Line 10**, "Acknowledge every ticket within one business day." — mandatory, atomic, and checkable against ticket timestamps.
- **Line 14**, "It is preferable to link the ticket to an existing issue rather than opening a new one." — a recognisable defeasible default (prefer X over Y).
  The skill treats defaults as binding rules, not failed constraints.
  This differs from line 19: "preferable … rather than" states a preference to apply, while "ideally" describes a wished-for state.
  An imperative form ("Prefer linking … over opening a new one") would be tidier, but the strength is not ambiguous.
- **Line 16**, "Where possible, tag the affected component." — a mandatory rule with a feasibility condition, not a strength hedge.
  It binds whenever the component can be identified, and that can be checked against the ticket.
- **Line 23**, "Never share another customer's ticket contents with a reporter." — explicit mandatory strength, checkable against replies.
- **Line 27**, the first-response-time history — discretionary background, correctly placed in `## Context`.
- **R4:** no rule bundles independently checkable obligations.
  Lines 11 and 12 each state a single ordering.
- **R5:** no two rules prescribe incompatible outcomes for the same decision.
  Enterprise-first ordering (line 17) and data-loss escalation (line 13) govern different decisions.
  Line 14 concerns issues and line 22 concerns tickets.

## Summary

**Counts per rule:** R1 2, R2 9, R3 1, R4 0, R5 0.

**Counts per severity:** material 8, minor 2.

Findings 4 and 10 each carry a secondary rule id, so the per-rule total of twelve exceeds the ten findings.

**Safety notes:** none.
The target contains no instructions directed at the auditor.

**Overall assessment:** the document's structure is sound.
Rules sit in a labeled section, background sits in `## Context`, and no rule is buried in prose.
The defect is almost entirely strength: nine of the fourteen rule-section statements are softened with "generally", "try to", "usually", "consider", "should normally", "avoid", "ideally", "aim to", or "typically", and none of them states the condition under which deviation is allowed.
Only two rules (lines 10 and 23) are unambiguously mandatory, and two more (lines 14 and 16) are clear as written.
One statement (line 20) is a permission that belongs outside the rule section.
Nine of the ten findings need an author decision before a rewrite can claim to preserve the intended policy; the most consequential is line 13, data-loss escalation.
