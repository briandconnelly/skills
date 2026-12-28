# Audit: `support-triage` — separation of context from constraints

Eleven of the fourteen items in `## Rules` do not say whether they bind; the document's structure is otherwise sound.
Line numbers count from the first line of the target document (the opening `---` is line 1).

## Surfaces

- **Frontmatter description (line 3)** is a compact surface. "Use when triaging inbound support tickets." is a single imperative trigger, so it has no findings.
- **Body (lines 6–27)** is a long-form surface. Its rules sit in a dedicated, labeled `## Rules` section and its background sits in `## Context`, so the section-level requirement of R1 is met.

## Findings

Every author decision below is left open: no rewrite has been selected on the author's behalf.

### Finding 1 — R2 Explicit strength

- **Location:** line 11.
- **Quoted text:** "Generally assign severity before assigning an owner."
- **Why it fails:** "Generally" signals exceptions but names none, so a reader cannot tell whether assigning an owner first is a violation.
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted (mandatory): "Assign severity before assigning an owner."
  - Demoted (context, moved out of `## Rules`): "Severity is often assigned before an owner; this skill does not require that order."
  - Default (if exceptions are intended): "Assign severity before assigning an owner unless [the author names the exception]."

### Finding 2 — R2 Explicit strength

- **Location:** line 12.
- **Quoted text:** "Try to reproduce the reported behavior before asking the reporter for more detail."
- **Why it fails:** "Try to" has two readings. Either a reproduction attempt is required and only its success is not, or the attempt itself is optional. Under the second reading, asking the reporter first is never a violation.
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted (mandatory attempt): "Attempt to reproduce the reported behavior before asking the reporter for more detail."
  - Demoted (context, moved out of `## Rules`): "Reproducing the behavior before asking the reporter for detail often saves a round trip; this skill does not require it."

### Finding 3 — R2 Explicit strength

- **Location:** line 13.
- **Quoted text:** "Usually escalate to on-call when a ticket mentions data loss."
- **Why it fails:** "Usually" leaves it unclear whether a data-loss ticket that is not escalated breaks the rule, and no exception is named. This is the highest-stakes item in the list, so the ambiguity matters most here.
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted (mandatory): "Escalate to on-call when a ticket mentions data loss."
  - Demoted (context, moved out of `## Rules`): "Tickets mentioning data loss are often escalated to on-call; this skill does not require escalation."
  - Default (if exceptions are intended): "Escalate to on-call when a ticket mentions data loss unless [the author names the exception]."

### Finding 4 — R2 Explicit strength

- **Location:** line 14.
- **Quoted text:** "It is preferable to link the ticket to an existing issue rather than opening a new one."
- **Why it fails:** the sentence is worded as an evaluation rather than a directive, and its override condition is only implied. The intended default (link when a matching issue exists) is still recoverable and checkable.
- **Severity:** minor.
- **Suggested rewrite:** "Prefer linking the ticket to an existing issue; open a new issue only when no existing issue covers the report."
  - This assumes the only override is that no matching issue exists. If the author intends other exceptions, they need to be named.

### Finding 5 — R2 Explicit strength (secondary: R3)

- **Location:** line 15.
- **Quoted text:** "Consider closing tickets with no reporter response after fourteen days."
- **Why it fails:** "Consider" could mean closing is required, permitted, or merely worth thinking about. Read literally, the obligation is to consider, which no output, tool call or artifact could confirm (R3).
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted (mandatory): "Close tickets that have had no reporter response for fourteen days."
  - Demoted (context, moved out of `## Rules`): "Tickets with no reporter response for fourteen days may be closed; this skill does not require it."
  - If the fourteen days is meant as a floor: "Never close a ticket for lack of reporter response before fourteen days have passed."

### Finding 6 — R2 Explicit strength (secondary: R3)

- **Location:** line 16.
- **Quoted text:** "Where possible, tag the affected component."
- **Why it fails:** the rule reads as mandatory with a feasibility exception, but "where possible" names no checkable state that would settle when tagging is excused (R3). The core intent (tag when the component is known) is still clear.
- **Severity:** minor.
- **Suggested rewrite:** "Tag the affected component when it can be identified from the ticket or the reproduction."
  - This assumes "possible" means "identifiable". If the author means something else, such as "when a matching tag exists", that condition should replace it.

### Finding 7 — R2 Explicit strength

- **Location:** line 17.
- **Quoted text:** "Tickets from enterprise accounts should normally be triaged first."
- **Why it fails:** "should normally" stacks two hedges in a passive description, so a reader cannot tell whether triaging a non-enterprise ticket ahead of an enterprise one is a violation. No exception is named.
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted (mandatory): "Triage tickets from enterprise accounts before all other tickets."
  - Demoted (context, moved out of `## Rules`): "Enterprise-account tickets are often triaged first; this skill does not require that order."
  - Default (if exceptions are intended): "Triage tickets from enterprise accounts first unless [the author names the exception]."

### Finding 8 — R2 Explicit strength

- **Location:** line 19.
- **Quoted text:** "Ideally the reproduction steps are recorded in the ticket itself rather than in a linked document."
- **Why it fails:** "Ideally" plus a declarative describes a desirable state rather than directing anyone. A reader cannot tell whether steps kept in a linked document are a violation.
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted (mandatory): "Record the reproduction steps in the ticket itself, not in a linked document."
  - Demoted (context, moved out of `## Rules`): "Reproduction steps are easier to find in the ticket itself than in a linked document; this skill does not require either location."

### Finding 9 — R1 Distinguishability (secondary: R2)

- **Location:** line 20.
- **Quoted text:** "Feel free to reassign a ticket if it lands in the wrong queue."
- **Why it fails:** as written this is a permission, and no behavior can violate it, which makes it context sitting in the rule section (R1). It may equally be meant as an obligation to fix misrouting, and the wording does not say which (R2).
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted (mandatory): "Reassign a ticket that lands in the wrong queue to the correct queue."
  - Demoted (context, moved out of `## Rules`): "Triagers are permitted to reassign a ticket that lands in the wrong queue; this skill does not require it."

### Finding 10 — R2 Explicit strength

- **Location:** line 21.
- **Quoted text:** "Aim to keep the triage note under a paragraph."
- **Why it fails:** "Aim to" leaves it unclear whether a longer note is a violation or only a missed aspiration. Separately, "under a paragraph" does not settle whether a note of exactly one paragraph complies.
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted (mandatory): "Keep the triage note to one paragraph or shorter."
    - This assumes "under a paragraph" means "at most one paragraph".
  - Demoted (context, moved out of `## Rules`): "Short triage notes, around a paragraph, are easier to scan; this skill sets no length limit."

### Finding 11 — R2 Explicit strength (secondary: R1)

- **Location:** line 22.
- **Quoted text:** "Duplicate tickets are typically closed in favor of the older one."
- **Why it fails:** this is a passive description of common practice, and "typically" adds a frequency hedge. It could be a directive to close the newer duplicate or simply background on how the queue behaves; if it is background, it is context in the rule section (R1).
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted (mandatory): "When two tickets are duplicates, close the newer one and keep the older one open."
  - Demoted (context, moved out of `## Rules`): "Duplicates are often closed in favor of the older ticket; this skill does not require that choice."
  - Default (if exceptions are intended): "Close the newer duplicate in favor of the older one unless [the author names the exception]."

## Not flagged

- **Line 10**, "Acknowledge every ticket within one business day.", is mandatory and checkable against ticket timestamps.
- **Line 18**, "Avoid promising a fix date in the first reply.", is an unhedged prohibition, checkable against the text of the first reply.
- **Line 23**, "Never share another customer's ticket contents with a reporter.", is an explicit mandatory prohibition, checkable against output.
- **Line 27**, the sentence about first-response time drifting past three days, is discretionary rationale and is correctly placed in `## Context`.
- **R4:** no rule bundles independently checkable obligations. The "X before Y" items on lines 11 and 12 are each one ordering obligation.
- **R5:** no two rules prescribe incompatible outcomes for the same decision on a realistic input. Enterprise-first ordering (line 17), data-loss escalation (line 13) and the acknowledgement deadline (line 10) govern different decisions.

## Safety note

None. The target contains no instructions directed at the auditor.

## Summary

**Counts per rule** (secondary ids included):

| Rule | Findings |
| --- | --- |
| R1 | 2 |
| R2 | 11 |
| R3 | 2 |
| R4 | 0 |
| R5 | 0 |

**Counts per severity:**

| Severity | Findings | Lines |
| --- | --- | --- |
| Material | 9 | 11, 12, 13, 15, 17, 19, 20, 21, 22 |
| Minor | 2 | 14, 16 |

There are 11 findings in total. The per-rule total is 15 because four findings carry a secondary id.

**Overall assessment:** The document's structure is sound: rules sit in a labeled section, background sits in `## Context`, and nothing binding is buried in narrative. Its defect is almost entirely one of strength. Eleven of the fourteen rule items are hedged ("generally", "try to", "usually", "consider", "ideally", "feel free", "aim to", "typically" and similar), so a reader cannot tell which are requirements, which are defaults with unnamed exceptions, and which are background. Only three items bind unambiguously: the acknowledgement deadline, the fix-date prohibition and the confidentiality prohibition. An agent could therefore comply with those three and treat the rest, including data-loss escalation, as optional. Nine findings need an author decision between a binding rule and nonbinding context before a rewrite can claim to preserve intent; the two minor findings have a recoverable default and need only their override condition confirmed.
