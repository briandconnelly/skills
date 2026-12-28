# Audit: `support-triage` — separation of context from constraints

Line numbers count from the opening `---` of the frontmatter as line 1.

Surfaces audited:

- **Frontmatter description** (line 3) is a compact surface.
- **Body** (lines 6–27) is a long-form surface with a dedicated `## Rules` section and a separate `## Context` section.

The document's structure is sound: rules and background are in separate labeled sections.
The defects are almost all about strength (R2): eight of the fourteen rule items are worded so that a reader cannot tell whether they bind.

## Findings

Every R2 finding below is an author decision.
The promoted rewrite is a binding rule; the demoted rewrite is nonbinding context that moves out of `## Rules` into `## Context`.
Where the original wording uses a frequency word ("generally", "usually", "normally", "typically"), a default alternative is also listed, because that wording suggests a rule with exceptions; the author must supply the exception, since the document does not name one.

**1. R2 Explicit strength**
Location: line 11.
Quoted text: "Generally assign severity before assigning an owner."
Why it fails: "Generally" hedges strength and no exception is named, so a reader cannot tell whether the ordering is mandatory, a default, or just a description of habit.
Severity: material.
Suggested rewrite (author decision):
- Promoted: "Assign severity before assigning an owner."
- Default: "Assign severity before assigning an owner unless [author names the exception]."
- Demoted: move to `## Context` as "Severity is often assigned before an owner; this skill does not require that order."

**2. R2 Explicit strength**
Location: line 13.
Quoted text: "Usually escalate to on-call when a ticket mentions data loss."
Why it fails: "Usually" leaves open which data-loss tickets are not escalated; an agent may treat escalation as optional on exactly the tickets where it matters most.
Severity: material.
Suggested rewrite (author decision):
- Promoted: "Escalate to on-call whenever a ticket mentions data loss."
- Default: "Escalate to on-call when a ticket mentions data loss unless [author names the exception]."
- Demoted: move to `## Context` as "Tickets mentioning data loss are often escalated to on-call; this skill does not require escalation."

**3. R2 Explicit strength (secondary: R3)**
Location: line 15.
Quoted text: "Consider closing tickets with no reporter response after fourteen days."
Why it fails: "Consider" does not say whether closing is required, a default, or merely permitted. As literally written, the obligation is to consider, and no output, tool call or artifact can show whether that happened (R3).
Severity: material.
Suggested rewrite (author decision):
- Promoted: "Close tickets that have had no reporter response for fourteen days."
- Demoted: move to `## Context` as "Tickets with no reporter response for fourteen days may be closed; this skill does not require it."

**4. R2 Explicit strength**
Location: line 17.
Quoted text: "Tickets from enterprise accounts should normally be triaged first."
Why it fails: "should normally" names no exception, so a reader cannot tell whether enterprise-first ordering binds or when it may be set aside.
Severity: material.
Suggested rewrite (author decision):
- Promoted: "Triage tickets from enterprise accounts before all other tickets."
- Default: "Triage tickets from enterprise accounts first unless [author names the exception]."
- Demoted: move to `## Context` as "Enterprise-account tickets are often triaged first; this skill does not require that order."

**5. R2 Explicit strength**
Location: line 19.
Quoted text: "Ideally the reproduction steps are recorded in the ticket itself rather than in a linked document."
Why it fails: "Ideally" plus a passive, descriptive construction states an aspiration, not a directive; a reader cannot tell whether steps kept in a linked document are a violation.
Severity: material.
Suggested rewrite (author decision):
- Promoted: "Record the reproduction steps in the ticket itself, not in a linked document."
- Demoted: move to `## Context` as "Reproduction steps recorded in the ticket itself are easier to find than those in a linked document; this skill does not require either location."

**6. R1 Distinguishability (secondary: R2)**
Location: line 20.
Quoted text: "Feel free to reassign a ticket if it lands in the wrong queue."
Why it fails: as written this is a permission, which cannot be violated, so it is context sitting in the rules section (R1). It may also be a softened instruction to reassign misrouted tickets, and the wording does not settle which (R2).
Severity: material — whether a misrouted ticket gets moved depends on the reading.
Suggested rewrite (author decision):
- Promoted: "Reassign a ticket that lands in the wrong queue."
- Demoted: move to `## Context` as "Triagers are permitted to reassign a ticket that lands in the wrong queue; this skill does not require it."

**7. R2 Explicit strength**
Location: line 21.
Quoted text: "Aim to keep the triage note under a paragraph."
Why it fails: "Aim to" makes a checkable length limit into an effort statement; a reader cannot tell whether a two-paragraph note is a violation.
Severity: material.
Suggested rewrite (author decision):
- Promoted: "Keep the triage note to one paragraph or less."
- Demoted: move to `## Context` as "Short triage notes, around a paragraph, are easier to scan; this skill sets no length limit."

**8. R2 Explicit strength (secondary: R1)**
Location: line 22.
Quoted text: "Duplicate tickets are typically closed in favor of the older one."
Why it fails: this describes what usually happens and does not direct the agent, and "typically" names no exception. It could be a rule or a statement of practice; if it is the latter, it is context inside `## Rules` (R1).
Severity: material.
Suggested rewrite (author decision):
- Promoted: "Close a duplicate ticket in favor of the older one."
- Default: "Close a duplicate ticket in favor of the older one unless [author names the exception]."
- Demoted: move to `## Context` as "Duplicate tickets are typically closed in favor of the older one; this skill does not require it."

## Not flagged

- **Line 3**, "Use when triaging inbound support tickets." — an imperative on a compact surface, which is how R1 asks such a surface to mark its rule.
- **Line 10**, "Acknowledge every ticket within one business day." — mandatory and checkable against ticket timestamps.
- **Line 12**, "Try to reproduce the reported behavior before asking the reporter for more detail." — "try to" describes the action, since a reproduction can fail; the obligation is to attempt it before asking, which is clear and checkable against the ticket history. If the author means the attempt itself is optional, this becomes an R2 finding.
- **Line 14**, "It is preferable to link the ticket to an existing issue rather than opening a new one." — a clear default (prefer X over Y), which the skill treats as a binding rule; the override, no matching issue exists, is implicit in the wording.
- **Line 16**, "Where possible, tag the affected component." — binding with a checkable condition: whether the component can be identified from the ticket.
- **Line 18**, "Avoid promising a fix date in the first reply." — a clear prohibition, checkable against the first reply.
- **Line 23**, "Never share another customer's ticket contents with a reporter." — mandatory and checkable against output.
- **Line 27**, the first-response-time history — discretionary context, correctly placed in `## Context`.
- **R4**: no rule bundles independently checkable obligations.
- **R5**: no two rules prescribe incompatible outcomes for the same decision. Enterprise-first ordering (line 17) and data-loss escalation (line 13) govern different decisions; linking to an existing issue (line 14) and closing duplicate tickets (line 22) act on different objects.

## Safety note

None. The document contains no instructions directed at the auditor.

## Summary

Counts per rule (secondary ids included): R1 2, R2 8, R3 1, R4 0, R5 0.
Counts per severity: material 8, minor 0.
Three findings carry a secondary rule id, so the per-rule total of eleven exceeds the eight findings.

The document separates rules from background correctly at the section level, and its two firmest rules (lines 10 and 23) are unambiguous and checkable. The weakness is strength: eight of the fourteen rule items are hedged with "generally", "usually", "consider", "normally", "ideally", "feel free", "aim to" or "typically", without naming an exception, so an agent cannot tell which of them bind. The most consequential is the data-loss escalation rule on line 13. All eight findings need an author decision between a binding rule and nonbinding context before a rewrite can claim to preserve the intended policy.
