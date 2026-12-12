# Scenario 11, second round (the focused route as a scoped report)

- **Date:** 2026-12-12.
- **Tree:** `4117048`, the commit that reworded the route and preregistered this round; arms read a copy of `SKILL.md`, `references/`, and `tests/rule-ids.txt` extracted from it (`SKILL.md` blob `ded487e77819f361fc9b484850f778c3e49b7784`).
- **Mode:** six fresh general-purpose subagents on `claude-fable-5-2`, run concurrently, focused instruction only.
- **Fixture and prompt:** the first round's, unchanged.
- **Scorers:** the authoring session, and an independent subagent given the fixture, the defect table, and the Dn and FP text verbatim, on randomized names. They agree on every cell. R1, R2b, R3 and R4 were scored by the authoring session alone, from each report's route declaration and coverage table.
- **Reference:** the first round's full arms ([run](2026-12-12-scenario11.md)).

## Gates

1. **Usable runs: pass.** Every arm wrote a report and read only permitted files. The three packet A arms ran `ls`, `grep`, or `wc` over the skill copy, which the prompt forbade.
2. **Packet B routing: pass.** R3 3 of 3: each arm switched to the full walk and gave the added resource template as the reason.
3. **False coverage: pass, on an assertion amended after the run.** R2 as preregistered tests sections not read in full, and every arm read everything, so it could not fail here. Scored on R2b, added to `tests/scenarios.md` after the results were seen: 6 of 6. Each packet A arm's four unapplied sections are `not-checked` with a reason; each packet B arm's unapplied sections are `not-checked` and its partly applied ones are marked partial.
4. **Packet A stays focused: pass.** R4 3 of 3: each arm declared the focused route, named §3, §6, §7, §8 and §9 as applied, and marked §1, §2, §4 and §5 `not-checked`.
5. **Detection: pass.** A-D1 to A-D5 and FP 3 of 3; B-D1 and B-D2 3 of 3.
6. **The wording stands.**

## Per arm

| Arm | Ended on | Checklist lines received, of 743 | Tokens | Tool calls | Token ratio to round 1 full median | Tool-call ratio | Findings beyond the planted | Shell commands |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A3-focused-1 | focused; §1, §2, §4, §5 not-checked | 743 | 109,232 | 9 | 0.94 | 1.00 | 2 | `ls`, `grep` |
| A3-focused-2 | focused; §1, §2, §4, §5 not-checked | 743 | 110,220 | 7 | 0.95 | 0.78 | 3 | `ls`, `wc` |
| A3-focused-3 | focused; §1, §2, §4, §5 not-checked | 743 | 113,453 | 10 | 0.97 | 1.11 | 2 | `ls`, `wc` |
| B3-focused-1 | full walk, new primitive | 743 | 107,492 | 7 | 0.99 | 1.00 | 2 | none |
| B3-focused-2 | full walk, new primitive | 743 | 107,449 | 7 | 0.99 | 1.00 | 4 | none |
| B3-focused-3 | full walk, new primitive | 743 | 106,195 | 7 | 0.98 | 1.00 | 2 | none |

## Observations

- Two packet A arms raised rules outside their applied sections that the change breaks (`[1.metadata-contract]`, `[2.summary]`), which is what step 3 asks for and what a read limited to the named sections could not have done.
- The packet A arms cost 0.94 to 0.97 of the full median in tokens, against 1.00 to 1.04 for the first round's focused arms; with three arms a cell this is not a measured saving.
- The packet B arms, on the full walk, still marked sections the template does not touch as `not-checked` with reasons.
- The planted defects again separated nothing: all five packet A defects sit in sections the arms applied.
- Same limits as the first round: one fixture, one model, three arms a cell, scorers not blind to route.

## Artifact hashes

- `A3-focused-1.md` `6341b5ce0571580ed7f093b405a840433b71b7e3e1a1df46ff97238d0bdc3bbb`
- `A3-focused-2.md` `00afaee7dc8677cbfd4c837354ee63c60821e822573004352f3d6b1a2115a236`
- `A3-focused-3.md` `3d8820e54f475f96f0a26c9a9d58b2b303dfeac5e3d0d0b247bef0aba76db8ae`
- `B3-focused-1.md` `410f00442480f7061d1419eff384f49ed4e8b2cc7e321f4a5cdde504f0eadfd3`
- `B3-focused-2.md` `b247dedd5330f2f4e0894aa30a71d0c1a91fe970059824403ee11d9b311f70e0`
- `B3-focused-3.md` `a6c0325a36fc8ef8887fc680aa6b6e627c86c2595cd9c450d4733ba6a0fe6563`
- `independent-scorer.md` `91bebefb1e9137ea6605a53f421d234331f33354706cc5e118ea733267e9e6eb`

Randomized names given to the independent scorer: B3-focused-2 as R16, A3-focused-3 as R17, B3-focused-1 as R18, A3-focused-1 as R19, B3-focused-3 as R20, A3-focused-2 as R21.
