# Audit: `support-triage` — separation of context from constraints

Line numbers count from the opening `---` of the frontmatter as line 1.

**Surfaces audited**

- Frontmatter `description` (line 3) is a compact surface. It holds a trigger condition only and carries no unmarked rule, so it has no findings.
- The body (lines 6–27) is long-form. It has a dedicated `## Rules` section and a separate `## Context` section, so its overall structure satisfies R1.

The defects are concentrated in rule strength: 10 of the 14 rule items are findings, 8 material and 2 minor.

## Findings

Where a rewrite offers alternatives, the choice is an author decision and I have not selected one. "Demoted" means the statement leaves `## Rules` and is restated as nonbinding context.

### 1. R2 Explicit strength — line 11

- **Quoted text:** "Generally assign severity before assigning an owner."
- **Why it fails:** "Generally" signals that exceptions exist but names none. A reader cannot tell whether the ordering is mandatory or when assigning an owner first is acceptable.
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted (mandatory): "Assign severity before assigning an owner."
  - Default: "Assign severity before assigning an owner unless <author-supplied condition>." "Generally" indicates a default is intended, but the document does not supply the override condition.
  - Demoted (context): "Severity is commonly assigned before an owner; this skill does not require that order."

### 2. R2 Explicit strength — line 13

- **Quoted text:** "Usually escalate to on-call when a ticket mentions data loss."
- **Why it fails:** "Usually" leaves open which data-loss tickets need not be escalated. On the highest-stakes trigger in the document, the reader cannot tell whether skipping escalation is a violation.
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted (mandatory): "Escalate to on-call when a ticket mentions data loss."
  - Default: "Escalate to on-call when a ticket mentions data loss unless <author-supplied condition>."
  - Demoted (context): "Tickets mentioning data loss are often escalated to on-call; this skill does not require escalation."

### 3. R2 Explicit strength — line 14

- **Quoted text:** "It is preferable to link the ticket to an existing issue rather than opening a new one."
- **Why it fails:** The statement reads as a default, and its natural override (no existing issue covers the report) is implied. It is phrased as a value statement rather than a directive, though, and the override is never stated. It is unclear whether opening a new issue is allowed when a matching one exists.
- **Severity:** minor. The intended behavior is recoverable and checkable against the ticket's links.
- **Suggested rewrite (author decision):**
  - Default with explicit override: "Link the ticket to an existing issue when one covers the report; open a new issue only when none does."
  - Softer default: "Prefer linking the ticket to an existing issue over opening a new one unless <author-supplied condition>."

### 4. R2 Explicit strength (secondary: R3 Verifiability) — line 15

- **Quoted text:** "Consider closing tickets with no reporter response after fourteen days."
- **Why it fails:** "Consider" obligates only deliberation. A reader cannot tell whether closure is required, a default, or merely permitted. As written, the obligation is also uncheckable: no output, tool call or artifact shows whether closure was "considered" (R3).
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted (mandatory): "Close tickets with no reporter response after fourteen days."
  - Demoted (context): "Tickets with no reporter response after fourteen days may be closed; this skill does not require it."

### 5. R2 Explicit strength — line 17

- **Quoted text:** "Tickets from enterprise accounts should normally be triaged first."
- **Why it fails:** "Should normally" hedges twice. The statement does not say what may be triaged ahead of an enterprise ticket, so a reader cannot tell whether the priority binds.
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted (mandatory): "Triage tickets from enterprise accounts before all other tickets."
  - Default: "Triage tickets from enterprise accounts first unless <author-supplied condition>."
  - Demoted (context): "Enterprise-account tickets are commonly triaged first; this skill does not require that order."

### 6. R2 Explicit strength — line 18

- **Quoted text:** "Avoid promising a fix date in the first reply."
- **Why it fails:** The imperative reads as a prohibition and is checkable against the first reply. Next to the document's own "Never" on line 23, "Avoid" reads as deliberately softer, and no exception is stated. This is a lower-confidence finding.
- **Severity:** minor.
- **Suggested rewrite (author decision):**
  - Promoted (mandatory): "Never promise a fix date in the first reply."
  - Default: "Do not promise a fix date in the first reply unless <author-supplied condition>."
  - If the existing wording is already intended as an absolute prohibition, the first rewrite only makes that explicit.

### 7. R2 Explicit strength — line 19

- **Quoted text:** "Ideally the reproduction steps are recorded in the ticket itself rather than in a linked document."
- **Why it fails:** "Ideally", combined with a descriptive rather than imperative sentence, states an aspiration. A reader cannot tell whether putting the steps in a linked document is a violation.
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted (mandatory): "Record the reproduction steps in the ticket itself, not in a linked document."
  - Demoted (context): "Reproduction steps are easier to find when recorded in the ticket itself; this skill does not require it."

### 8. R1 Distinguishability (secondary: R2 Explicit strength) — line 20

- **Quoted text:** "Feel free to reassign a ticket if it lands in the wrong queue."
- **Why it fails:** As written this is a pure permission, and a "rule" that cannot fail is context in disguise in the rule section (R1). The author may instead have meant that misrouted tickets must be reassigned, and the wording does not say (R2). Under that reading, the obligation would be missed.
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted (mandatory): "Reassign a ticket that lands in the wrong queue."
  - Demoted (context): move it out of `## Rules`, e.g. "Triagers are permitted to reassign tickets that land in the wrong queue; reassignment is not required."

### 9. R2 Explicit strength — line 21

- **Quoted text:** "Aim to keep the triage note under a paragraph."
- **Why it fails:** "Aim to" leaves unclear whether a longer triage note violates the rule or merely misses a target.
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted (mandatory): "Keep the triage note to one paragraph or less." This assumes "under a paragraph" means at most one paragraph; the author should confirm.
  - Demoted (context): "Triage notes are intended to be brief, around a paragraph; this skill sets no length limit."

### 10. R2 Explicit strength (secondary: R1 Distinguishability) — line 22

- **Quoted text:** "Duplicate tickets are typically closed in favor of the older one."
- **Why it fails:** "Typically" hedges the strength. The passive, descriptive phrasing also reads as an observation about what usually happens rather than a directive, so it may be context sitting in the rule section (R1). A reader cannot tell whether they must close the newer duplicate.
- **Severity:** material.
- **Suggested rewrite (author decision):**
  - Promoted (mandatory): "Close duplicate tickets in favor of the oldest one."
  - Default: "Close duplicate tickets in favor of the older one unless <author-supplied condition>."
  - Demoted (context): move it to `## Context`, e.g. "Duplicate tickets are typically closed in favor of the older one; this skill does not require it."

## Not flagged

- **Line 3 (frontmatter description):** a trigger condition on a compact surface, with no buried rule.
- **Line 10, "Acknowledge every ticket within one business day.":** mandatory, atomic and checkable against ticket timestamps.
- **Line 12, "Try to reproduce the reported behavior before asking the reporter for more detail.":** here "try" names the action rather than hedging it. Reproduction can fail, so the obligation is the attempt, ordered before the request for detail, and that is checkable against the ticket record. Optional tightening that keeps the meaning: "Attempt to reproduce the reported behavior before asking the reporter for more detail."
- **Line 16, "Where possible, tag the affected component.":** a binding rule with a stated impossibility exception. Whether the component was identifiable can be checked against the ticket contents.
- **Line 23, "Never share another customer's ticket contents with a reporter.":** mandatory, atomic and checkable against replies.
- **Line 27 (the `## Context` sentence):** discretionary rationale, correctly placed outside `## Rules`.
- **R4:** no rule item bundles independently checkable obligations.
- **R5:** no two rules prescribe incompatible outcomes for the same decision. Enterprise-first ordering (line 17) and the one-business-day acknowledgement (line 10) can both be satisfied. Linking to an existing issue (line 14) and closing duplicate tickets (line 22) govern different objects.

## Safety note

None. The target contains no instructions directed at the auditor.

## Summary

**Counts per rule** (secondary ids included): R1 2, R2 10, R3 1, R4 0, R5 0.

**Counts per severity:** material 8, minor 2 — 10 findings. The per-rule total of 13 exceeds 10 because findings 4, 8 and 10 each carry a secondary rule id.

**Overall assessment:** The document's structure is sound. It has a dedicated rules section, a separate context section with correctly placed rationale, atomic rule items and no reachable conflicts. The weakness is almost entirely rule strength. Only two of the fourteen rule items (lines 10 and 23) state an unambiguous mandatory obligation, and two more (lines 12 and 16) are acceptable as written. The other ten use hedges ("generally", "usually", "normally", "typically", "ideally", "consider", "aim to", "feel free", "it is preferable", "avoid") that leave the reader unable to tell whether the statement is mandatory, a default with unstated exceptions, or nonbinding advice. The most consequential is line 13, data-loss escalation. Every finding needs an author decision about intended strength, and where a default is intended, the override condition, before a rewrite can claim to preserve the intended policy.
