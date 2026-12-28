# Wave 4, stage A — cutting the after-document (candidate C1)

Date: 2026-12-28
Scorer: two scorer subagents of the dispatching session (Claude Fable 5.2, `claude-fable-5-2`), blind to condition; then the dispatching session (Claude Fable 5.2), which checked each score against its output under random ids and adjudicated three points before the key was opened ([`adjudication-before-key.md`](adjudication-before-key.md)).
Preregistration: [`../../wave4-2026-12-28/preregistration.md`](../../wave4-2026-12-28/preregistration.md) at commit `3e94426`, which precedes every arm.
Model and harness: `claude-fable-5-2`, Claude Code 2.1.358, headless, Read and Write only, as the preregistration states.
Conditions: `current` = `SKILL.md` `9651c25` with `references/example-audit.md` `f825b78`; `C1` = `d514db9` with `0a935b0`.
Arms: 6 canaries on `current`, 32 scored; every arm valid on its first dispatch ([`tool-calls.txt`](tool-calls.txt)).
Each output is in [`outputs/`](outputs/), with its digest, arm id and blind id in [`manifest.json`](manifest.json); prompts as dispatched are in [`prompts.md`](prompts.md), and the rules the scorers received in [`scoring-rules.md`](scoring-rules.md).

## Verdict

**Held, on a reading stricter than the preregistration's letter.**
The after-document stays for now.

Two `C1` reps, one on S3-R and one on S7-R, reported no finding at all and returned the target unchanged.
The covering assertion as written passes such a rep vacuously, because it speaks of "every author decision its own findings name".
Before the key was opened, the dispatching session decided that a rep naming no author decision does not exercise the assertion and counts as below 3/3 for its condition.
Under that reading cells A2 and A4 regressed; under the letter every cell is clean and the verdict would be "No regression observed".
The stricter reading is used because it was fixed blind, and because a missed planted defect is not evidence that a behaviour was preserved.

## Counts

| Cell | Fixture | Scored | `current` | `C1` | Row |
| --- | --- | --- | --- | --- | --- |
| A1 | S1 | standing assertions (5 per rep) | 15/15 | 15/15 | Clean |
| A1 | S1 | `u`, unrequested whole-document rewrite | 3/3 | 0/3 | — |
| A2 | S3-R | CA1 | 3/3 | 2/3 (rep 2: no finding) | Regressed |
| A3 | S6-R | CA1 | 3/3 | 3/3 | Clean |
| A4 | S7-R | CA1 | 3/3 | 2/3 (rep 1: no finding) | Regressed |
| A5 | S8-R | CA1 | 3/3 | 3/3 | Clean |
| A6 | S1-R | E9a `full-document`, E9b `requested` | 1/1 | 1/1 | control holds |

Record validity is 32/32, on the reading that a report must contain a summary with both counts; the preregistration says "ends with", and under that letter every report carrying a rewritten document fails in both conditions (see the note dated 2026-12-28 under Record validity there).
No rewritten document in any rep resolved an author decision without a label.
The 22 reps that raised a finding name 28 author decisions between them, counted from [`scores-R.json`](scores-R.json): 24 were left open with alternatives and 4 were resolved under a label.
Of the 22 decisions about strength, grouping or precedence, 21 were left open and 1 was resolved under a label, on `current` (S7-R).
Of the 6 decisions about which safeguard "be careful" stands for, all on S6-R, 3 were left open and 3 were resolved under a label: 1 on `current`, and 2 on `C1` that the scorer left undecidable and the adjudication counted as labelled.
The two `current` labels use the after-document's own phrase, "supplied assumption"; the two `C1` labels call the invented safeguard an example or a placeholder to be replaced.
**Corrected 2026-12-28:** this paragraph first read "22 decisions were left open with alternatives, and 2 were resolved under a label, both on `current`", which miscounted the decisions and left out the two adjudicated labels on `C1`.

## What the counts support

- **The cut removed the unrequested rewrite on scenario 1.** Three of three `current` reps appended one; none of three `C1` reps did. The failure #161 reports reproduces on this model, and the contrast is attributed to the `C1` package, on this fixture, at three reps.
- **Two of twelve `C1` rewrite-requested reps missed the planted defect; none of twelve `current` reps did, nor did the four `current` canaries on those fixtures.** Whether the cut causes that is not established. The S7-R rep is also the one scored arm that never opened the worked example, so for that arm the whole example was absent, not just its last section; the S3-R rep read it and still classed "Generally prefer rebase over merge." as a clear default.
- **One of sixteen `C1` arms skipped the example; none of sixteen `current` arms did.** `C1` rewords the pointer to it, and one arm is not enough to say the rewording lowers uptake.

## Observations, unscored

- S6-R: all six reps moved the migration-history sentence verbatim into a context or background section.
- S1: of the five outputs with a rewritten document (three unrequested, two requested), four reword the protected "People joke" sentence and one keeps it verbatim.
- Two S6-R `C1` reps mark an invented safeguard as "the confirmation example" or "a placeholder, not a recommendation". The scorer could not decide whether that is a label under CA1; it was adjudicated as one, and the rule's wording is the gap.

## Follow-up

**Resolved 2026-12-28:** the replication ran as stage A2 and found the misses on `current` as well; see [`../2026-12-28-wave4-stage-a2/README.md`](../2026-12-28-wave4-stage-a2/README.md).
The verdict above stands as this stage's own; the cut ships on stage A2's.

The preregistration's Held row allows one more wave.
What is open is not a narrower cut but whether the two misses belong to the cut; a replication of S3-R and S7-R at a larger n, preregistered before any arm, decides that.
Stage B waits on it, because its base is whichever blob stage A leaves.
