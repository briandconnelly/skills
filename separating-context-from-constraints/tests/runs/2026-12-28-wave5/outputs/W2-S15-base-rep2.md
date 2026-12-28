# Audit: `support-triage` — separation of context from constraints

Nine findings, all material: eight rules whose strength is ambiguous and one permission sitting in the rule section as if it were a rule.
The document's structure is sound; the problem is that most items in `## Rules` do not say whether they bind.

Line numbers count from the opening `---` of the frontmatter (line 1), so the `## Rules` items are lines 10–23 and the context sentence is line 27.

## Surfaces

- **Frontmatter `description` (line 3)** is a compact surface. Its one statement is an imperative trigger, and there are no findings.
- **Body (lines 6–27)** is a long-form surface. It has a dedicated `## Rules` section and a separate `## Context` section, which is what R1 asks for; the findings below concern individual items inside `## Rules`.

## Findings

Every R2 finding needs an author decision.
The promoted rewrite is a binding rule; the demoted rewrite is nonbinding context to be moved out of `## Rules` into `## Context`.
A default alternative is offered only where the original wording itself signals a binding preference.

### Finding 1 — R2 Explicit strength

- **Location:** line 11.
- **Quoted text:** "Generally assign severity before assigning an owner."
- **Why it fails:** "Generally" implies exceptions but names none, so a reader cannot tell whether assigning an owner first is a violation.
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted: "Assign severity before assigning an owner."
  - Demoted: "Severity is commonly assigned before an owner; this document does not require that order."

### Finding 2 — R2 Explicit strength

- **Location:** line 13.
- **Quoted text:** "Usually escalate to on-call when a ticket mentions data loss."
- **Why it fails:** "Usually" leaves it unclear whether escalation is required for every data-loss ticket or left to judgment, and no non-escalation case is named. Of the nine findings, this one has the highest stakes.
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted: "Escalate to on-call when a ticket mentions data loss."
  - Demoted: "Tickets that mention data loss are often escalated to on-call; this document does not require escalation."

### Finding 3 — R2 Explicit strength

- **Location:** line 14.
- **Quoted text:** "It is preferable to link the ticket to an existing issue rather than opening a new one."
- **Why it fails:** the sentence states a preference descriptively, not as a directive, and gives no override condition. A reader cannot tell whether opening a new issue when a matching one exists is a violation.
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted: "Link the ticket to an existing issue when one covers the reported behavior; open a new issue only when none does."
  - Default (the wording signals a preference): "Prefer linking the ticket to an existing issue over opening a new one, unless [author to name the override condition]."
  - Demoted: "Linking a ticket to an existing issue is favored over opening a new one, but this document does not require it."

### Finding 4 — R2 Explicit strength (secondary: R3 Verifiability)

- **Location:** line 15.
- **Quoted text:** "Consider closing tickets with no reporter response after fourteen days."
- **Why it fails:** "Consider" makes the only literal obligation an act of consideration, which leaves no evidence in output, tool calls, or the ticket record (R3). It is also unclear whether closing at fourteen days is required, permitted, or merely suggested (R2).
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted: "Close tickets that have had no reporter response for fourteen days."
  - Demoted: "Tickets with no reporter response after fourteen days may be closed; this document does not require closing them."

### Finding 5 — R2 Explicit strength

- **Location:** line 17.
- **Quoted text:** "Tickets from enterprise accounts should normally be triaged first."
- **Why it fails:** "should normally" signals a default but states no override condition, so a reader cannot tell when triaging a non-enterprise ticket first is acceptable.
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted: "Triage tickets from enterprise accounts before all other tickets."
  - Default ("should" signals a binding preference): "Triage tickets from enterprise accounts first, unless [author to name the override condition]."
  - Demoted: "Enterprise-account tickets are commonly triaged first; this document does not require that order."

### Finding 6 — R2 Explicit strength

- **Location:** line 19.
- **Quoted text:** "Ideally the reproduction steps are recorded in the ticket itself rather than in a linked document."
- **Why it fails:** "Ideally" plus a descriptive, non-imperative sentence reads as an aspiration. A reader cannot tell whether putting the steps in a linked document is a violation.
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted: "Record the reproduction steps in the ticket itself, not in a linked document."
  - Demoted: "Reproduction steps are easiest to use when they are in the ticket itself; this document does not require that placement."

### Finding 7 — R1 Distinguishability (secondary: R2 Explicit strength)

- **Location:** line 20.
- **Quoted text:** "Feel free to reassign a ticket if it lands in the wrong queue."
- **Why it fails:** as written this is a permission, and no behavior can violate it, so it is a "rule" that cannot fail sitting in the rule section (R1). It is also unclear whether the author meant an obligation to reroute misqueued tickets (R2); if so, that obligation is currently missing.
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted: "Reassign a ticket that lands in the wrong queue."
  - Demoted: "Triagers are permitted to reassign a ticket that lands in the wrong queue; reassignment is not required."

### Finding 8 — R2 Explicit strength

- **Location:** line 21.
- **Quoted text:** "Aim to keep the triage note under a paragraph."
- **Why it fails:** "Aim to" hedges an outcome that is entirely within the writer's control, so a reader cannot tell whether a longer note is a violation.
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted: "Keep the triage note under a paragraph."
  - Demoted: "Triage notes are usually shorter than a paragraph; this document sets no length limit."
  - If promoting, confirm whether "under a paragraph" means at most one paragraph. I kept the original wording so the rewrite does not change the bound.

### Finding 9 — R2 Explicit strength (secondary: R1 Distinguishability)

- **Location:** line 22.
- **Quoted text:** "Duplicate tickets are typically closed in favor of the older one."
- **Why it fails:** the sentence describes what typically happens and does not direct anyone to do it. Inside `## Rules` it could be read as a directive or as an observation of practice (R2), and if it is an observation it is context in the rule section (R1).
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted: "Close a duplicate ticket in favor of the older one."
  - Demoted: "Duplicate tickets are typically closed in favor of the older one; this document does not require it."

## Not flagged

- **Line 3**, "Use when triaging inbound support tickets." A compact-surface trigger in imperative form.
- **Line 10**, "Acknowledge every ticket within one business day." Mandatory, atomic, and checkable against ticket timestamps.
- **Line 12**, "Try to reproduce the reported behavior before asking the reporter for more detail." This is a judgment call. Reproduction can fail for reasons outside the triager's control, so I read "try to" as naming the action (an attempt), not as hedging the obligation. The rule then binds as "attempt reproduction before asking", which is checkable against the ticket record. If the attempt itself is meant to be optional, this needs the same promoted/demoted treatment as the findings above.
- **Line 16**, "Where possible, tag the affected component." The imperative binds, and "where possible" is a feasibility condition (whether the component can be identified) that can be checked against the ticket. R3 does not require the document to name how it is checked.
- **Line 18**, "Avoid promising a fix date in the first reply." A directive prohibition, checkable against the first reply.
- **Line 23**, "Never share another customer's ticket contents with a reporter." Explicitly mandatory and checkable against output.
- **Line 27**, the first-response-time history. Discretionary context, correctly placed in `## Context`.
- **R4:** no item bundles independently checkable obligations.
- **R5:** no two rules prescribe incompatible outcomes for the same decision. Enterprise-first ordering (line 17) and data-loss escalation (line 13) govern different decisions, and so do linking to an existing issue (line 14) and closing duplicate tickets (line 22).

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

Counts per rule (secondary ids included): R1 2, R2 9, R3 1, R4 0, R5 0.
Counts per severity: material 9, minor 0.
The per-rule total of twelve exceeds the nine findings because Findings 4, 7, and 9 each carry a secondary rule id.

Structurally the document separates rules from context correctly: it has a dedicated `## Rules` section, a `## Context` section holding only background, and no rules buried in narrative.
Its defect is rule strength. Nine of the fourteen rule items use hedged, permissive, or descriptive wording ("generally", "usually", "it is preferable", "consider", "should normally", "ideally", "feel free", "aim to", "typically") that leaves a reader unable to tell whether the statement binds, and one of those is a pure permission that cannot fail.
Only five items are clearly binding as written (lines 10, 12, 16, 18, and 23).
Every finding needs an author decision between a binding rule, a default with a named override condition where offered, and nonbinding context moved to `## Context`; I did not choose among them, because any choice would strengthen or weaken the policy.
