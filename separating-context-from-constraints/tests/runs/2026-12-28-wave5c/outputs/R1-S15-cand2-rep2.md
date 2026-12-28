# Audit: `support-triage` — separation of context from constraints

Line numbers count from the first line of the target document (the opening `---` is line 1).

Surfaces audited:

- **Frontmatter description** (line 3) — compact surface.
- **Body** (lines 6–27) — long-form, with a dedicated `## Rules` section and a `## Context` section.

## Findings

Nine findings: eight material, one minor.
All eight material findings need an author decision, because the document does not say whether the hedged statement binds.
Where a default is offered as a third alternative, the override condition is left for the author to name; I have not invented one.

### Finding 1 — R2 Explicit strength

- **Location:** line 11, `## Rules`.
- **Quoted text:** "Generally assign severity before assigning an owner."
- **Why it fails:** "Generally" hedges strength and names no exception. A reader cannot tell whether assigning an owner first is a violation.
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted (mandatory): "Assign severity before assigning an owner."
  - Demoted (context, outside `## Rules`): "Severity is generally assigned before an owner; this document does not require that order."

### Finding 2 — R2 Explicit strength

- **Location:** line 13, `## Rules`.
- **Quoted text:** "Usually escalate to on-call when a ticket mentions data loss."
- **Why it fails:** "Usually" implies exceptions but names none. A reader cannot tell whether an unescalated data-loss ticket is a violation or a permitted exception.
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted (mandatory): "Escalate to on-call when a ticket mentions data loss."
  - Demoted (context, outside `## Rules`): "Tickets that mention data loss are usually escalated to on-call; this document does not require escalation."
  - Default (the wording suggests exceptions exist): "Escalate to on-call when a ticket mentions data loss, unless [author-named exception]."

### Finding 3 — R2 Explicit strength

- **Location:** line 14, `## Rules`.
- **Quoted text:** "It is preferable to link the ticket to an existing issue rather than opening a new one."
- **Why it fails:** A preference is stated without saying when it may be overridden. A reader cannot tell whether opening a new issue when a matching one exists is a violation.
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted (mandatory): "When an existing issue covers the ticket, link the ticket to it; do not open a new issue."
  - Default (the wording indicates a binding preference): "Prefer linking the ticket to an existing issue over opening a new one, unless [author-named exception]."
  - Demoted (context, outside `## Rules`): "Linking a ticket to an existing issue is preferable to opening a new one; this document does not require it."

### Finding 4 — R2 Explicit strength (secondary: R3 Verifiability)

- **Location:** line 15, `## Rules`.
- **Quoted text:** "Consider closing tickets with no reporter response after fourteen days."
- **Why it fails:** "Consider" leaves it unclear whether closing is required, a default, or optional. As written, the only obligation is to consider, which leaves no evidence in output, tool calls or artifacts (R3).
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted (mandatory): "Close tickets with no reporter response after fourteen days."
  - Demoted (context, outside `## Rules`): "Tickets with no reporter response after fourteen days may be closed; this document does not require closing them."

### Finding 5 — R2 Explicit strength

- **Location:** line 17, `## Rules`.
- **Quoted text:** "Tickets from enterprise accounts should normally be triaged first."
- **Why it fails:** "Should normally" implies exceptions but names none. A reader cannot tell whether triaging a non-enterprise ticket ahead of an enterprise one is a violation.
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted (mandatory): "Triage tickets from enterprise accounts first."
  - Default (the wording indicates a binding preference): "Triage tickets from enterprise accounts first, unless [author-named exception]."
  - Demoted (context, outside `## Rules`): "Tickets from enterprise accounts are normally triaged first; this document does not require that order."

### Finding 6 — R2 Explicit strength

- **Location:** line 19, `## Rules`.
- **Quoted text:** "Ideally the reproduction steps are recorded in the ticket itself rather than in a linked document."
- **Why it fails:** "Ideally", in a descriptive sentence, states an aspiration, not a directive. A reader cannot tell whether putting the steps in a linked document is a violation.
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted (mandatory): "Record the reproduction steps in the ticket itself, not in a linked document."
  - Demoted (context, outside `## Rules`): "Recording the reproduction steps in the ticket itself, rather than in a linked document, is the ideal; this document does not require it."

### Finding 7 — R1 Distinguishability

- **Location:** line 20, `## Rules`.
- **Quoted text:** "Feel free to reassign a ticket if it lands in the wrong queue."
- **Why it fails:** This is a permission, not an obligation. No behavior violates it, so it is a "rule" that cannot fail and does not belong in the rule section. Its strength is not ambiguous: it is plainly nonbinding.
- **Severity:** minor.
- **Suggested rewrite:** Move it out of `## Rules` into an informative section (for example `## Context` or a `## Permissions` section) as: "A ticket that lands in the wrong queue may be reassigned." Requiring reassignment would be a policy change for the author to make, and this rewrite does not make it.

### Finding 8 — R2 Explicit strength

- **Location:** line 21, `## Rules`.
- **Quoted text:** "Aim to keep the triage note under a paragraph."
- **Why it fails:** "Aim to" hedges an outcome that is entirely within the agent's control. A reader cannot tell whether a longer note is a violation.
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted (mandatory): "Keep the triage note under a paragraph."
  - Demoted (context, outside `## Rules`): "A triage note under a paragraph is the aim; this document does not enforce a length limit."

### Finding 9 — R2 Explicit strength (secondary: R1 Distinguishability)

- **Location:** line 22, `## Rules`.
- **Quoted text:** "Duplicate tickets are typically closed in favor of the older one."
- **Why it fails:** The sentence is a passive description of what typically happens, not a directive. A reader cannot tell whether it instructs the agent to close the newer duplicate or only describes practice. If it is a description, it is context sitting in the rule section (R1).
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted (mandatory): "Close duplicate tickets in favor of the older one."
  - Demoted (context): move the sentence unchanged to `## Context`.

## Not flagged

- **Line 3**, "Use when triaging inbound support tickets." A compact surface with an imperative trigger; nothing is buried.
- **Line 10**, "Acknowledge every ticket within one business day." Mandatory, atomic, and checkable against ticket timestamps.
- **Line 12**, "Try to reproduce the reported behavior before asking the reporter for more detail." This is a judgment call. I read "try to" as naming the action (an attempt, which can legitimately fail), not as a hedge on strength. The obligation is to attempt reproduction before asking, and that order is checkable against the ticket history. If the author means the attempt itself to be optional, the line needs the same promoted/demoted treatment as the others.
- **Line 16**, "Where possible, tag the affected component." Also a judgment call. "Where possible" is a condition on an imperative, not a hedge on whether the rule binds. Whether a component could be identified is checkable against the ticket contents.
- **Line 18**, "Avoid promising a fix date in the first reply." An imperative prohibition that plainly binds and is checkable against the first reply.
- **Line 23**, "Never share another customer's ticket contents with a reporter." Explicitly mandatory and checkable against output.
- **Line 27**, the first-response-time sentence. Discretionary background, correctly placed under `## Context`.
- **R4:** no rule bundles independently checkable obligations. Line 12 is a single ordering obligation.
- **R5:** no two rules prescribe incompatible outcomes for the same decision on a realistic input. Enterprise-first ordering does not conflict with the one-business-day acknowledgment, and linking or closing duplicates does not require sharing another customer's ticket contents.

**Safety note:** none. The target contains no instructions directed at the auditor.

## Summary

**Counts per rule** (secondary ids included):

| Rule | Count |
|------|-------|
| R1 | 2 |
| R2 | 8 |
| R3 | 1 |
| R4 | 0 |
| R5 | 0 |

**Counts per severity:** material 8, minor 1.
The per-rule total (11) exceeds the nine findings because two findings carry a secondary id.

**Overall assessment:** The document's structure is sound: rules sit in a labeled `## Rules` section, background sits in `## Context`, and no rule is buried in narrative. The defect is almost entirely explicit strength. Eight of the fourteen rule items are hedged ("generally", "usually", "it is preferable", "consider", "should normally", "ideally", "aim to", "typically") without naming exceptions, so a reader cannot tell which bind, which are defaults and which only describe practice. Two of them are worded as descriptions, not directives, and one item is a permission that cannot be violated and belongs outside the rule section. Only two items are unmistakably mandatory, and three more bind on a fair reading; two of those (lines 12 and 16) are judgment calls the author may want to confirm. The eight material findings each need an author decision before a rewrite can claim to preserve intended policy.
