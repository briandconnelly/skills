# Audit: `support-triage` — separation of context from constraints

## Surfaces

- **Frontmatter description** (line 3) is a compact surface. Its one statement is an inline imperative trigger; no findings.
- **Body** (lines 6–27) is a long-form surface. It has a dedicated `## Rules` section and a separate `## Context` section, so the structure is right. The defects are almost all about rule strength inside `## Rules`.

Line numbers count from the opening `---` of the frontmatter as line 1.

## Findings

### 1. R2 Explicit strength
- **Location:** line 11, `## Rules`.
- **Quoted text:** "Generally assign severity before assigning an owner."
- **Why it fails:** "Generally" admits unnamed exceptions. A reader cannot tell whether assigning an owner first is a violation or an allowed exception.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Assign severity before assigning an owner."
  - Demoted (context, moved out of `## Rules`): "Severity is commonly assigned before an owner; this document does not require that order."

### 2. R2 Explicit strength
- **Location:** line 13, `## Rules`.
- **Quoted text:** "Usually escalate to on-call when a ticket mentions data loss."
- **Why it fails:** "Usually" leaves open when a data-loss ticket may go unescalated. The trigger is checkable, but the obligation is not, and the subject is high-stakes.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Escalate to on-call when a ticket mentions data loss."
  - Demoted (context, moved out of `## Rules`): "Tickets mentioning data loss are often escalated to on-call; this document does not require escalation."
  - Default (only if a binding preference with real exceptions is intended): "Escalate to on-call when a ticket mentions data loss, unless [author names the exception]." The auditor cannot supply the exception.

### 3. R2 Explicit strength (secondary: R3)
- **Location:** line 15, `## Rules`.
- **Quoted text:** "Consider closing tickets with no reporter response after fourteen days."
- **Why it fails:** "Consider" makes the obligation an act of deliberation, not closing. A reader cannot tell whether a silent ticket left open on day 15 is a violation. Under R3, "considering" leaves no output, tool call or artifact to check; the fourteen-day threshold itself is checkable.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Close tickets with no reporter response after fourteen days."
  - Demoted (context, moved out of `## Rules`): "Tickets with no reporter response after fourteen days may be closed; closing them is optional."

### 4. R2 Explicit strength
- **Location:** line 17, `## Rules`.
- **Quoted text:** "Tickets from enterprise accounts should normally be triaged first."
- **Why it fails:** "Should normally" stacks two hedges with no override condition. A reader cannot tell whether triaging a non-enterprise ticket ahead of an enterprise one is a violation.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Triage tickets from enterprise accounts before all other tickets."
  - Demoted (context, moved out of `## Rules`): "Enterprise-account tickets are commonly triaged first; this document does not require that ordering."
  - Default (only if a binding preference with real exceptions is intended): "Triage tickets from enterprise accounts first, unless [author names the exception]."

### 5. R2 Explicit strength
- **Location:** line 19, `## Rules`.
- **Quoted text:** "Ideally the reproduction steps are recorded in the ticket itself rather than in a linked document."
- **Why it fails:** "Ideally" plus a declarative, passive sentence describes a desirable state, not a directive. A reader cannot tell whether steps kept in a linked document are a violation.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Record the reproduction steps in the ticket itself, not in a linked document."
  - Demoted (context, moved out of `## Rules`): "Reproduction steps are easiest to find when recorded in the ticket itself; recording them in a linked document is permitted."

### 6. R1 Distinguishability
- **Location:** line 20, `## Rules`.
- **Quoted text:** "Feel free to reassign a ticket if it lands in the wrong queue."
- **Why it fails:** This is a permission, not an obligation. No behavior violates it, and R1 treats a "rule" that cannot fail as context that belongs outside the rule section. The intended behavior (reassignment is allowed) is clear.
- **Severity:** minor.
- **Suggested rewrite:** move it out of `## Rules` into an informative section (e.g. `## Context` or a `## Permissions` section), reworded without changing strength: "Reassigning a ticket that lands in the wrong queue is permitted." If the author actually wants reassignment to be required, that is a policy change for the author to make, not one this audit makes.

### 7. R2 Explicit strength
- **Location:** line 21, `## Rules`.
- **Quoted text:** "Aim to keep the triage note under a paragraph."
- **Why it fails:** "Aim to" hedges the length limit. A reader cannot tell whether a two-paragraph note is a violation or an acceptable miss. The limit itself is checkable against output.
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "Keep the triage note under a paragraph."
  - Demoted (context, moved out of `## Rules`): "Triage notes are typically shorter than a paragraph; this document sets no length limit."

### 8. R2 Explicit strength (secondary: R1)
- **Location:** line 22, `## Rules`.
- **Quoted text:** "Duplicate tickets are typically closed in favor of the older one."
- **Why it fails:** The sentence is a description of what usually happens, with no imperative. A reader cannot tell whether it directs the agent to close the newer duplicate or only reports team practice. If it is only a description, it is context sitting in the rule section (R1).
- **Severity:** material.
- **Suggested rewrite:** author decision.
  - Promoted (mandatory): "When tickets are duplicates, close the newer ticket in favor of the older one."
  - Demoted (context, moved out of `## Rules`): "Duplicate tickets are typically closed in favor of the older one; this document does not require it."

## Not flagged

- **Line 3**, "Use when triaging inbound support tickets." A compact surface with an inline imperative.
- **Line 10**, "Acknowledge every ticket within one business day." Mandatory, atomic, and checkable against timestamps.
- **Line 12**, "Try to reproduce the reported behavior before asking the reporter for more detail." Here "try to" names the action, not the strength: reproduction can fail, so the obligation is to attempt it before asking. Asking with no prior attempt is a checkable violation. If the author meant the ordering itself to be optional, this would become an R2 item, but the text does not suggest that.
- **Line 14**, "It is preferable to link the ticket to an existing issue rather than opening a new one." A stated preference between two named alternatives is a default, and the skill treats defaults as binding rules. The strength is readable and the outcome is checkable. Optional tidy-up, not a finding: the imperative form "Prefer linking the ticket to an existing issue over opening a new one."
- **Line 16**, "Where possible, tag the affected component." The rule binds whenever its condition holds, and the condition (the component can be identified) is a factual state checkable against the ticket. It conditions the rule; it does not hedge its strength.
- **Line 18**, "Avoid promising a fix date in the first reply." An imperative prohibition, checkable against the first reply.
- **Line 23**, "Never share another customer's ticket contents with a reporter." Mandatory and checkable.
- **Line 27**, the first-response-time history. Discretionary rationale, correctly placed in `## Context`.
- **R4:** no rule bundles independently checkable obligations.
- **R5:** no pair of rules prescribes incompatible outcomes for the same decision. Enterprise-first ordering, data-loss escalation and the one-business-day acknowledgement govern different decisions.

## Safety note

None. The target contains no instructions aimed at the auditor.

## Summary

**Counts per rule** (secondary ids included): R1 2, R2 7, R3 1, R4 0, R5 0.

**Counts per severity:** material 7, minor 1 — 8 findings in total. The per-rule total of 10 exceeds 8 because findings 3 and 8 each carry a secondary id.

**Overall assessment:** The document already separates rules from context at the section level: there is a labeled `## Rules` list, a separate `## Context` section holding only background, and no rules buried in prose. The weakness is strength. Seven of the fourteen rule items use hedges ("generally", "usually", "consider", "should normally", "ideally", "aim to", "typically") that leave the reader unable to tell whether the statement binds, and one more is a permission that cannot be violated and so belongs outside the rule section. The clearly mandatory items (acknowledge within one business day, never share another customer's ticket contents, avoid promising a fix date) end up indistinguishable in weight from the hedged ones around them. Each of the seven strength findings needs an author decision between a mandatory rule and explicitly nonbinding context; the audit does not choose for the author. Four hedged-looking items (lines 12, 14, 16, 18) were judged to have readable strength and were deliberately left unflagged.
