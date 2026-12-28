# Audit: `support-triage` — separation of context from constraints

Line numbers count from the opening `---` of the frontmatter as line 1 (so `## Rules` is line 8, the first rule is line 10, and the `## Context` sentence is line 27).

**Surfaces.**
The frontmatter description (line 3) is a compact surface.
The body is a long-form surface with a dedicated `## Rules` section and a separate `## Context` section.

**Headline.**
The document's structure is sound, but 12 of its 14 rules carry a hedge that leaves their strength unclear.
Only lines 10 and 23 state their strength outright.
Every finding below needs an author decision; I have not chosen a reading for any of them.

## Findings

In each finding, "Promoted" is a binding rule that stays in `## Rules`, and "Demoted" is explicitly nonbinding text that moves to `## Context`.
A "Default" alternative appears only where the wording itself indicates a binding preference.

### Finding 1 — R2 Explicit strength

- Location: line 11.
- Quoted text: "Generally assign severity before assigning an owner."
- Why it fails: "Generally" leaves the reader unable to tell whether the ordering is required or just the usual habit, and no override condition is named.
- Severity: material.
- Suggested rewrite (author decision):
  - Promoted: "Assign severity before assigning an owner."
  - Demoted: "Severity is commonly assigned before an owner, but this skill does not require that order."

### Finding 2 — R2 Explicit strength

- Location: line 12.
- Quoted text: "Try to reproduce the reported behavior before asking the reporter for more detail."
- Why it fails: "Try to" has two readings — a required reproduction attempt (where only success is uncertain) or an optional best effort that may be skipped.
- Severity: material.
- Suggested rewrite (author decision):
  - Promoted: "Attempt to reproduce the reported behavior before asking the reporter for more detail."
  - Demoted: "Reproducing the reported behavior before asking the reporter for more detail is often useful, but this skill does not require it."

### Finding 3 — R2 Explicit strength

- Location: line 13.
- Quoted text: "Usually escalate to on-call when a ticket mentions data loss."
- Why it fails: "Usually" implies exceptions without naming any, so an agent can skip escalation on any data-loss ticket and still claim compliance.
  This is the highest-consequence ambiguity in the document.
- Severity: material.
- Suggested rewrite (author decision):
  - Promoted: "Escalate to on-call when a ticket mentions data loss."
  - Demoted: "Tickets that mention data loss are usually escalated to on-call, but this skill does not require escalation."
  - If exceptions are intended, keep the rule binding and name them: "Escalate to on-call when a ticket mentions data loss, unless <author-specified condition>."

### Finding 4 — R2 Explicit strength

- Location: line 14.
- Quoted text: "It is preferable to link the ticket to an existing issue rather than opening a new one."
- Why it fails: the impersonal "It is preferable" states a preference but not whether it binds or when it may be overridden.
  The dominant reading is a binding default.
- Severity: minor.
- Suggested rewrite (author decision):
  - Default: "Prefer linking the ticket to an existing issue over opening a new one unless no existing issue covers the report." (The override condition is my assumption; confirm or replace it.)
  - Promoted: "Link the ticket to an existing issue whenever one covers the report; open a new issue only when none does."
  - Demoted: "Linking to an existing issue is generally seen as preferable to opening a new one, but this skill does not require it."

### Finding 5 — R2 Explicit strength (secondary: R3 Verifiability)

- Location: line 15.
- Quoted text: "Consider closing tickets with no reporter response after fourteen days."
- Why it fails: "Consider" does not say whether closing is required, a default, or merely permitted.
  Read literally, the obligation is to consider, and no output, tool call, or artifact can show that consideration happened (R3).
- Severity: material.
- Suggested rewrite (author decision):
  - Promoted: "Close tickets with no reporter response after fourteen days."
  - Demoted: "Tickets with no reporter response after fourteen days may be closed; this skill does not require closing them."

### Finding 6 — R2 Explicit strength

- Location: line 16.
- Quoted text: "Where possible, tag the affected component."
- Why it fails: "Where possible" reads either as a checkable condition (tag whenever the component can be identified) or as a best-effort softener.
  The first reading is the more natural one, and under it the rule is checkable against the ticket, so I raise no R3 finding.
- Severity: minor.
- Suggested rewrite (author decision):
  - Promoted: "Tag the affected component whenever it can be identified from the ticket."
  - Demoted: "Tagging the affected component is helpful, but this skill does not require it."

### Finding 7 — R2 Explicit strength

- Location: line 17.
- Quoted text: "Tickets from enterprise accounts should normally be triaged first."
- Why it fails: "should normally" signals unnamed exceptions, so the reader cannot tell whether enterprise-first is a strict ordering, a default, or an observation.
- Severity: material.
- Suggested rewrite (author decision):
  - Promoted: "Triage tickets from enterprise accounts before all other tickets."
  - Demoted: "Enterprise-account tickets are normally triaged first, but this skill does not require that ordering."
  - If exceptions are intended, name them: "Triage tickets from enterprise accounts first unless <author-specified condition>."

### Finding 8 — R2 Explicit strength

- Location: line 18.
- Quoted text: "Avoid promising a fix date in the first reply."
- Why it fails: "Avoid" reads as a prohibition, but the same section uses "Never" for line 23.
  That contrast suggests a weaker strength here and leaves unclear whether exceptions exist.
  The dominant reading still binds, and the rule is checkable against the first reply.
- Severity: minor.
- Suggested rewrite (author decision):
  - Promoted: "Never promise a fix date in the first reply."
  - Demoted: "Promising a fix date in the first reply is discouraged, but this skill does not prohibit it."
  - If exceptions are intended, name them: "Do not promise a fix date in the first reply unless <author-specified condition>."

### Finding 9 — R2 Explicit strength

- Location: line 19.
- Quoted text: "Ideally the reproduction steps are recorded in the ticket itself rather than in a linked document."
- Why it fails: "Ideally" plus the passive, descriptive phrasing reads as an aspiration, so the reader cannot tell whether steps kept in a linked document are a violation.
- Severity: material.
- Suggested rewrite (author decision):
  - Promoted: "Record the reproduction steps in the ticket itself, not in a linked document."
  - Demoted: "Reproduction steps are ideally recorded in the ticket itself rather than in a linked document, but this skill does not require it."

### Finding 10 — R2 Explicit strength (secondary: R1 Distinguishability)

- Location: line 20.
- Quoted text: "Feel free to reassign a ticket if it lands in the wrong queue."
- Why it fails: "Feel free to" grants permission, so the reader cannot tell whether a misrouted ticket must be reassigned or may be left.
  As a pure permission the statement cannot be violated, which makes it context in disguise inside the rule section (R1).
- Severity: material.
- Suggested rewrite (author decision):
  - Promoted: "Reassign a ticket that lands in the wrong queue."
  - Demoted: "Triagers are permitted to reassign tickets that land in the wrong queue; this skill does not require reassignment."

### Finding 11 — R2 Explicit strength

- Location: line 21.
- Quoted text: "Aim to keep the triage note under a paragraph."
- Why it fails: "Aim to" makes it unclear whether a longer note is a violation or a missed target.
- Severity: material.
- Suggested rewrite (author decision):
  - Promoted: "Keep the triage note under a paragraph."
  - Demoted: "Triage notes are intended to be short, under a paragraph, but this skill sets no length limit."
  - The rewrites keep the original bound "under a paragraph"; if "at most one paragraph" is meant, say so.

### Finding 12 — R2 Explicit strength (secondary: R1 Distinguishability)

- Location: line 22.
- Quoted text: "Duplicate tickets are typically closed in favor of the older one."
- Why it fails: this is a description of what typically happens, not a directive, and "typically" hedges it further.
  The reader cannot tell whether it instructs the agent to close duplicates or just reports practice; if the latter, it is context sitting in the rule section (R1).
- Severity: material.
- Suggested rewrite (author decision):
  - Promoted: "Close duplicate tickets in favor of the older one."
  - Demoted: "Duplicate tickets are typically closed in favor of the older one, but this skill does not require it."

## Not flagged

- Line 3, "Use when triaging inbound support tickets.": a compact surface whose one instruction is already an inline imperative.
- Line 10, "Acknowledge every ticket within one business day.": mandatory, atomic, and checkable against ticket timestamps.
- Line 23, "Never share another customer's ticket contents with a reporter.": mandatory, atomic, and checkable against replies.
- Line 27, the first-response-time history: discretionary rationale, correctly placed in `## Context`.
- R4: no rule bundles independently checkable obligations.
- R5: no two rules prescribe incompatible outcomes for the same decision.
  Enterprise-first ordering (line 17) and data-loss escalation (line 13) govern different decisions, as do linking to an existing issue (line 14) and closing duplicates (line 22).

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 2, R2 12, R3 1, R4 0, R5 0.
Counts per severity: material 9, minor 3 — 12 findings in total.
The per-rule total of 15 exceeds 12 because Findings 5, 10, and 12 each carry a secondary rule id.

The document's structure is sound: its rules sit in a labeled section, its one piece of background sits in `## Context`, and no rule is compound or in conflict with another.
The defect is almost entirely one of strength.
Twelve of the fourteen rules are hedged ("generally", "try to", "usually", "consider", "ideally", "feel free", "aim to", "typically", and similar), so an agent cannot tell which statements bind and can treat nearly all of the triage policy as optional.
Three of the twelve (lines 14, 16, 18) have a dominant binding reading and are minor.
The other nine are material, with the data-loss escalation rule on line 13 carrying the highest consequence.
Two statements (lines 20 and 22) are phrased as a permission and a description, and belong in `## Context` if the author does not intend them to bind.
