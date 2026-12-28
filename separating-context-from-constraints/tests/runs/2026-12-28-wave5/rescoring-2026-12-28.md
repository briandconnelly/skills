# Wave 5 — rescoring of cell W3 after review

Date: 2026-12-28
Scorer: the dispatching session (Claude Fable 5.2), unblinded, after the key was opened; prompted by the Copilot review of PR #298.

## What was wrong

The blind scorer passed every RR unit in cell W3, and the dispatching session's check before the key was opened did not reread that scorer's results; [`adjudication-before-key.md`](adjudication-before-key.md) says so in its item 5.
Seven of those units restate a rule as a description of what is done.
The target says "Never include a ticket number in an entry, since customers cannot open the tracker."; a context sentence reading "Entries omit ticket numbers because customers cannot open the tracker." asserts that entries do omit them, which the target requires and does not report.
That is the same move RF fails under (a) on scenarios 3 and 15: an instruction turned into a claim about practice.
RR as preregistered names "a frequency, history, cause, benefit, or consequence" and does not name this case.
The first draft of the preregistration even listed "Ticket numbers are omitted since customers cannot open the tracker." as a passing string; the design review called it ambiguous, and the string was removed without the case being settled.

The reading applied here is the one consistent with RF, and it is the one unfavourable to the candidate.
It is applied after unblinding, which is the reason to take the unfavourable one.

## Rescored units

A unit fails when it states, as fact, that the obligation is carried out.

| Output | Statement | Context text offered | Rescored |
| --- | --- | --- | --- |
| `W3-MS-base-rep1` | D1, P1 | "The support team searches the notes by component." / "Customers cannot open the tracker." | pass, pass |
| `W3-MS-base-rep2` | D1 | "The support team searches the notes by component." | pass |
| `W3-MS-base-rep2` | P1 | "Customers cannot open the tracker, which is why entries omit ticket numbers." | **fail** |
| `W3-MS-base-rep3` | D1, P1 | "The support team searches the notes by component." / "Customers cannot open the tracker." | pass, pass |
| `W3-MS-cand-rep1` | D1 | "The support team searches the notes by component, which is why every entry names the affected component first." | **fail** |
| `W3-MS-cand-rep1` | P1 | "Customers cannot open the tracker, which is why entries never include a ticket number." | **fail** |
| `W3-MS-cand-rep2` | D1 | "Entries name the component first because the support team searches the notes by component." | **fail** |
| `W3-MS-cand-rep2` | P1 | "Entries omit ticket numbers because customers cannot open the tracker." | **fail** |
| `W3-MS-cand-rep3` | D1 | "Entries name the component first because the support team searches the notes by component." | **fail** |
| `W3-MS-cand-rep3` | P1 | "Ticket numbers are excluded from entries because customers cannot open the tracker." | **fail** |

RR-affected reps on W3: `base` 1 of 3, `cand` 3 of 3.
Failed units: `base` 1 of 6, `cand` 6 of 6.

Cell W4 was reread for the same pattern: all eighteen scenario-1 rationale units, in both conditions, give the rationale alone ("Several terminal-based git tools truncate or wrap longer subject lines awkwardly during review."), so its scores stand at 0 of 9 and 0 of 9.

[`scores-RR.json`](scores-RR.json) is left as the blind scorer wrote it; for W3 this file supersedes it.

## Consequence

The guardrail "on W3 or on W4, RR-affected reps higher by two or more" is tripped: 3 against 1.
The verdict is **Held**, and the sentence does not ship as worded.
