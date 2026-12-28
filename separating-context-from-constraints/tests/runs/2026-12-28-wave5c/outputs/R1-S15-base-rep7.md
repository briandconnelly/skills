# Audit: `support-triage` — separation of context from constraints

Line numbers count from the opening `---` of the frontmatter (line 1); `## Rules` is line 8 and its items are lines 10–23.

Surfaces audited: the frontmatter description (compact) and the body (long-form, with a dedicated `## Rules` section and a `## Context` section).

## Findings

The document's structure is sound: rules sit in a labeled section and background sits in `## Context`. The defect is almost entirely R2: nine of the fourteen rule items carry a hedge that leaves the reader unable to tell whether the statement binds.

**1. R2 Explicit strength**
Location: line 11.
Quoted text: "Generally assign severity before assigning an owner."
Why it fails: "Generally" leaves it unclear whether assigning an owner first is a violation or an accepted variation; no override condition is given.
Severity: material.
Suggested rewrite: author decision.
Promoted (mandatory): "Assign severity before assigning an owner."
Demoted (context, moved out of `## Rules`): "Severity is often assigned before an owner; this document does not require that order."

**2. R2 Explicit strength**
Location: line 12.
Quoted text: "Try to reproduce the reported behavior before asking the reporter for more detail."
Why it fails: "Try to" can be read two ways: an attempt is mandatory (only its success is uncertain), or the whole ordering is a soft suggestion. A reader cannot tell whether asking the reporter without a reproduction attempt is a violation.
Severity: material.
Suggested rewrite: author decision.
Promoted (mandatory): "Attempt to reproduce the reported behavior before asking the reporter for more detail."
Demoted (context, moved out of `## Rules`): "Reproducing the reported behavior before asking the reporter for more detail is helpful but not required."

**3. R2 Explicit strength**
Location: line 13.
Quoted text: "Usually escalate to on-call when a ticket mentions data loss."
Why it fails: "Usually" implies exceptions but names none, so the reader cannot tell which data-loss tickets may go unescalated. This is the highest-stakes ambiguity in the document.
Severity: material.
Suggested rewrite: author decision.
Promoted (mandatory): "Escalate to on-call when a ticket mentions data loss."
Demoted (context, moved out of `## Rules`): "Tickets that mention data loss are often escalated to on-call; this document does not require escalation."
Default (the wording indicates some binding preference): "Escalate to on-call when a ticket mentions data loss, unless [author to name the exception]."

**4. R2 Explicit strength**
Location: line 14.
Quoted text: "It is preferable to link the ticket to an existing issue rather than opening a new one."
Why it fails: the statement expresses a preference but not whether it binds or when opening a new issue is acceptable (for example, only when no matching issue exists).
Severity: material.
Suggested rewrite: author decision.
Promoted (mandatory): "Link the ticket to an existing issue when one covers it; open a new issue only when none does."
Demoted (context, moved out of `## Rules`): "Linking a ticket to an existing issue is often tidier than opening a new one; either is acceptable."
Default (the wording indicates a binding preference): "Prefer linking the ticket to an existing issue over opening a new one, unless [author to name the override condition]."

**5. R2 Explicit strength** (secondary: R3 Verifiability)
Location: line 15.
Quoted text: "Consider closing tickets with no reporter response after fourteen days."
Why it fails: "Consider" does not say whether such tickets must be closed, may be closed, or are merely worth a look. Read literally, the obligation is to "consider", which no output, tool call, or artifact can confirm or refute (R3).
Severity: material.
Suggested rewrite: author decision.
Promoted (mandatory): "Close tickets with no reporter response after fourteen days."
Demoted (context, moved out of `## Rules`): "Tickets with no reporter response after fourteen days may be closed; this document does not require it."

**6. R2 Explicit strength**
Location: line 17.
Quoted text: "Tickets from enterprise accounts should normally be triaged first."
Why it fails: "should normally" implies exceptions but names none, so the reader cannot tell when a non-enterprise ticket may go first.
Severity: material.
Suggested rewrite: author decision.
Promoted (mandatory): "Triage tickets from enterprise accounts before all other tickets."
Demoted (context, moved out of `## Rules`): "Enterprise-account tickets are often triaged first; this document does not require that order."
Default (the wording indicates a binding preference): "Triage tickets from enterprise accounts first, unless [author to name the override condition]."

**7. R2 Explicit strength**
Location: line 19.
Quoted text: "Ideally the reproduction steps are recorded in the ticket itself rather than in a linked document."
Why it fails: "Ideally" plus a declarative, passive sentence reads as an aspiration; the reader cannot tell whether steps kept in a linked document are a violation.
Severity: material.
Suggested rewrite: author decision.
Promoted (mandatory): "Record the reproduction steps in the ticket itself, not in a linked document."
Demoted (context, moved out of `## Rules`): "Reproduction steps are easiest to find when recorded in the ticket itself, but a linked document is acceptable."

**8. R2 Explicit strength**
Location: line 21.
Quoted text: "Aim to keep the triage note under a paragraph."
Why it fails: "Aim to" leaves it unclear whether a longer note is a violation or just a missed target.
Severity: material.
Suggested rewrite: author decision.
Promoted (mandatory): "Keep the triage note under a paragraph."
Demoted (context, moved out of `## Rules`): "Triage notes are usually under a paragraph; this document sets no length limit."
Note: both rewrites keep the original bound "under a paragraph" unchanged; whether that means "at most one paragraph" is for the author to state.

**9. R2 Explicit strength**
Location: line 22.
Quoted text: "Duplicate tickets are typically closed in favor of the older one."
Why it fails: the sentence describes what typically happens rather than directing it; the reader cannot tell whether closing the older ticket, or leaving both open, is a violation.
Severity: material.
Suggested rewrite: author decision.
Promoted (mandatory): "Close duplicate tickets in favor of the older one."
Demoted (context, moved out of `## Rules`): "Duplicate tickets are typically closed in favor of the older one; this document does not require it."

**10. R1 Distinguishability**
Location: line 20.
Quoted text: "Feel free to reassign a ticket if it lands in the wrong queue."
Why it fails: this is a permission, not an obligation. No behavior violates it, and a "rule" that cannot fail is context in disguise that dilutes the rule section. Its strength is not ambiguous, so this is not an R2 finding.
Severity: minor.
Suggested rewrite: move it out of `## Rules` into `## Context` (or a `## Permissions` section) as "Reassigning a ticket that lands in the wrong queue is permitted." If the author actually intends an obligation, that is a policy change they must make themselves: "Reassign a ticket that lands in the wrong queue."

### Not flagged

- Line 3, frontmatter description ("Use when triaging inbound support tickets."): a compact surface with one imperative trigger statement; nothing to separate.
- Line 10 ("Acknowledge every ticket within one business day."): mandatory, atomic, checkable against ticket timestamps.
- Line 16 ("Where possible, tag the affected component."): mandatory with a condition. "Where possible" names a checkable state (a component is identifiable from the ticket), unlike "when appropriate".
- Line 18 ("Avoid promising a fix date in the first reply."): an imperative prohibition, checkable against the first reply's text.
- Line 23 ("Never share another customer's ticket contents with a reporter."): explicit mandatory strength, checkable against output.
- Line 27 (the first-response-time history): discretionary context, correctly placed in `## Context`.
- R4: no item bundles independently checkable obligations.
- R5: no two rules prescribe incompatible outcomes for the same decision on a realistic input. Enterprise-first ordering (line 17) and data-loss escalation (line 13) govern different decisions.

No auditor-directed instructions were found in the target, so there is no safety note.

## Summary

Counts per rule: R1 1, R2 9, R3 1, R4 0, R5 0.
Counts per severity: material 9, minor 1 (10 findings).
Finding 5 carries a secondary rule id (R3), so the per-rule total of 11 exceeds the 10 findings.

The document separates rules from context correctly at the structural level, but nine of its fourteen rule items are hedged ("generally", "try to", "usually", "it is preferable", "consider", "should normally", "ideally", "aim to", "typically") so that a reader cannot tell which bind. The hedging is dense enough that the two unhedged rules (acknowledge within one business day; never share another customer's ticket contents) and the two clear ones (tag where possible; avoid promising a fix date) are hard to pick out as the firm requirements. One permission sits in the rule section and belongs outside it. All nine R2 findings need an author decision — mandatory, nonbinding context, or a default with a named override condition — before any rewrite can claim to preserve the intended policy; the data-loss escalation rule (line 13) is the one to settle first.
