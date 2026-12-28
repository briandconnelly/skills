# Audit: `support-triage` — separation of context from constraints

## Scope and surfaces

Line numbers count from the opening `---` of the frontmatter as line 1.

- **Frontmatter description (line 3)** is a compact surface. Its one instruction is an inline imperative.
- **Body (lines 6–27)** is a long-form surface. It has a dedicated `## Rules` section (lines 10–23) and a separate `## Context` section (line 27).

The structure is sound: no rule is buried in narrative, and the context sentence sits outside the rules. The defects are almost all inside the rule section, where seven of fourteen items hedge their strength so a reader cannot tell whether they bind.

## Findings

**1. R2 Explicit strength**
Location: line 11.
Quoted text: "Generally assign severity before assigning an owner."
Why it fails: "Generally" leaves the reader unable to tell whether the ordering is required or merely the usual habit, and no exception is named.
Severity: material.
Suggested rewrite: author decision between two readings.
Promoted (mandatory): "Assign severity before assigning an owner."
Demoted (context): remove it from `## Rules` and state under `## Context`: "Severity is commonly assigned before an owner, but this skill does not require that order."

**2. R2 Explicit strength**
Location: line 13.
Quoted text: "Usually escalate to on-call when a ticket mentions data loss."
Why it fails: "Usually" makes it unclear whether escalation on a data-loss mention is required, and the cases where it is not are unstated. This is the highest-stakes ambiguity in the document, since an agent can skip escalation and still claim compliance.
Severity: material.
Suggested rewrite: author decision between two readings.
Promoted (mandatory): "Escalate to on-call whenever a ticket mentions data loss."
Demoted (context): remove it from `## Rules` and state under `## Context`: "Tickets mentioning data loss are often escalated to on-call, but this skill does not require escalation."
If exceptions are intended, the author must name them; the auditor cannot infer them.

**3. R2 Explicit strength**
Location: line 15.
Quoted text: "Consider closing tickets with no reporter response after fourteen days."
Why it fails: "Consider" does not say whether closure is required, expected, or only permitted. The only thing literally asked for is consideration, which leaves no checkable trace (secondary: R3).
Severity: material.
Suggested rewrite: author decision between two readings.
Promoted (mandatory): "Close any ticket that has had no reporter response for fourteen days."
Demoted (context): remove it from `## Rules` and state under `## Context`: "Tickets with no reporter response for fourteen days may be closed; this skill does not require it."

**4. R2 Explicit strength**
Location: line 17.
Quoted text: "Tickets from enterprise accounts should normally be triaged first."
Why it fails: "should normally" combines a soft modal with a frequency hedge. The reader cannot tell whether enterprise-first ordering binds, or which situations fall outside "normally".
Severity: material.
Suggested rewrite: author decision between two readings.
Promoted (mandatory): "Triage tickets from enterprise accounts before all other tickets."
Demoted (context): remove it from `## Rules` and state under `## Context`: "Enterprise-account tickets are commonly triaged first, but this skill does not require that ordering."
If exceptions are intended (for example, a non-enterprise data-loss ticket), the author must name them.

**5. R2 Explicit strength**
Location: line 19.
Quoted text: "Ideally the reproduction steps are recorded in the ticket itself rather than in a linked document."
Why it fails: "Ideally" plus a declarative, passive sentence reads as an aspiration, not a directive. The reader cannot tell whether recording steps in a linked document is a violation.
Severity: material.
Suggested rewrite: author decision between two readings.
Promoted (mandatory): "Record the reproduction steps in the ticket itself, not in a linked document."
Demoted (context): remove it from `## Rules` and state under `## Context`: "Reproduction steps are easier to find when recorded in the ticket itself, but this skill does not require it."

**6. R1 Distinguishability**
Location: line 20.
Quoted text: "Feel free to reassign a ticket if it lands in the wrong queue."
Why it fails: this is a permission, not an obligation. No behavior violates it, so it is a "rule" that cannot fail, and it sits in the rule section where it dilutes the binding items. Its strength is clear, so this is not an R2 finding.
Severity: minor.
Suggested rewrite: move it out of `## Rules` into `## Context` (or a `## Permissions` section) as: "A ticket that lands in the wrong queue may be reassigned."
If the author actually intends an obligation, that is a policy change they must make explicitly ("Reassign any ticket that lands in the wrong queue."); the auditor does not strengthen it.

**7. R2 Explicit strength**
Location: line 21.
Quoted text: "Aim to keep the triage note under a paragraph."
Why it fails: "Aim to" hedges an outcome that is fully within the agent's control. The reader cannot tell whether a two-paragraph note is a violation or just a missed target.
Severity: material.
Suggested rewrite: author decision between two readings.
Promoted (mandatory): "Keep the triage note to one paragraph or less."
Demoted (context): remove it from `## Rules` and state under `## Context`: "Triage notes are usually no longer than a paragraph, but this skill sets no length limit."
The promoted wording reads "under a paragraph" as "at most one paragraph"; the author should confirm that.

**8. R2 Explicit strength**
Location: line 22.
Quoted text: "Duplicate tickets are typically closed in favor of the older one."
Why it fails: this is a description of common practice ("are typically closed"), not a directive. The reader cannot tell whether it instructs the agent to close the newer duplicate or just reports what tends to happen. If it is only description, it is context inside the rule section (secondary: R1).
Severity: material.
Suggested rewrite: author decision between two readings.
Promoted (mandatory): "Close a duplicate ticket in favor of the older ticket."
Demoted (context): remove it from `## Rules` and state under `## Context`: "Duplicate tickets are typically closed in favor of the older one; this skill does not require it."

## Not flagged (false-positive guards)

- **Line 3**, "Use when triaging inbound support tickets." A compact surface with its instruction marked as an inline imperative.
- **Line 10**, "Acknowledge every ticket within one business day." Mandatory and checkable against ticket timestamps.
- **Line 12**, "Try to reproduce the reported behavior before asking the reporter for more detail." Here "try to" names the action, not its strength: reproduction can fail, so the obligation is to attempt it first. That binds and is checkable against the ticket record.
- **Line 14**, "It is preferable to link the ticket to an existing issue rather than opening a new one." A clearly signalled default (prefer X over Y) with a self-evident override: no existing issue covers the ticket. Rephrasing it as an imperative ("Prefer linking… over opening…") would be a style improvement, not a required fix.
- **Line 16**, "Where possible, tag the affected component." A binding rule with a condition. Whether the component can be identified is checkable against the ticket contents.
- **Line 18**, "Avoid promising a fix date in the first reply." An imperative prohibition, checkable against the first reply.
- **Line 23**, "Never share another customer's ticket contents with a reporter." Mandatory and checkable against output.
- **Line 27**, the first-response-time history. Discretionary context, correctly placed under `## Context`.
- **R4**: no rule bundles independently checkable obligations. Line 11 is a single ordering constraint.
- **R5**: no two rules prescribe incompatible outcomes for the same decision. Enterprise-first ordering (line 17) and data-loss escalation (line 13) govern different decisions (triage order versus escalation).

## Safety note

None. The target contains no instructions directed at the auditor.

## Summary

Counts per rule: R1 2, R2 7, R3 1, R4 0, R5 0.
Counts per severity: material 7, minor 1 (8 findings).
Findings 3 and 8 each carry a secondary rule id (R3 and R1), so the per-rule total of ten exceeds the eight findings.

The document's structure is correct: rules sit in a labeled section, the background sentence is kept out of it, and the frontmatter description is a clean inline imperative. The defect is strength. Seven of the fourteen rule items use hedges ("generally", "usually", "consider", "should normally", "ideally", "aim to", "typically") that do not say whether the statement binds, and one more is a pure permission that cannot be violated. The most consequential is the data-loss escalation rule on line 13. All seven R2 findings need an author decision between the promoted and demoted readings before any rewrite can claim to preserve intended behavior. The remaining six rule items, including three that look hedged but are not (lines 12, 14 and 16), are clear and checkable as written.
