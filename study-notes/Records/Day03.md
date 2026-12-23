# Day 03 — Python reading 2: if / elif / else

- Calendar date: 2026-12-18 (Fri)
- Date folder: C:\Users\oclai\GitProjects\12182026\ (branches.py, test_branches.py)
- Done when: Map every branch to one test input — **Done**

## Main hands-on
- Read branches.py: shipping_tier (5 branches), judge_label (3), bug_priority (4) = 12 code branches.
- Built a branch map on her own; found all 4 untested branches (freight, review, P2, P3) and the planted bug: judge_label used `> 0.8` instead of `>= 0.8`.
- Caught an ambiguous requirement in my chat summary ("0.5–0.8 review" — is 0.8 pass or review?). The file docstring was correct.
- Chose boundary inputs herself (1 for standard, 0.5 for review, 20.1 for freight); learned BVA = test both sides of each edge.
- Listed negative cases: non-numeric, None, typo severity, non-bool is_blocker, missing argument.
- Read new red text: `DID NOT RAISE TypeError` → spec gap, not a confirmed bug; xfail with reason.
- Fixed `>` → `>=` and added input validation (TypeError for wrong type, ValueError for invalid severity; bool rejected in shipping_tier). Final run: **21 passed**.

## Interview Q&A
- What is a rubric? Why pass/fail instead of a 1–5 score? (binary criteria, inter-annotator agreement, judge calibration, actionable failures; pairwise comparison for graded quality / version comparison).

## Tests written (by Claire, test_branches.py)
- shipping: freight (20.1), negative raises ValueError, None → TypeError, string → TypeError
- judge: review at 0.5, None → TypeError, string → TypeError
- bug_priority: medium → P2, low → P3, is_blocker None → TypeError, severity None → TypeError, "invalid" → ValueError
- 9 given + 12 new = 21 tests, all passing

## Model answers learned
- Parameter vs argument; required vs default parameter; missing argument → TypeError.
- Branch coverage + BVA: "expected 'pass', got 'review'" because `>` instead of `>=`.
- DID NOT RAISE = code returned normally; check the spec → spec gap → open question + xfail.
- ValueError (right type, bad value) vs TypeError (wrong type).
- Minimal fix vs scope creep: fix only the bug; recommend validation separately.

## Weak spots
- Said the function "will return false" — the function returns "review"; the ASSERT fails. Say expected/got/line.
- Wrote `1 =< w` (Python: `1 <= w`).
- Skipped the red run with her new tests before fixing (went straight to green).
- Changed behavior beyond the bug fix without flagging it (scope creep risk in live builds).
- Still open: judge_label(True) → "pass"; out-of-range scores (-0.1, 1.5) not rejected; test_shipping_standard still uses 3; test names (boundary_no_value_error, none_numeric).

## Answer key
- Original run: 8 passed, 1 failed (test_judge_pass_at_boundary: assert 'review' == 'pass').
- Her 20 tests on the original code: 17 passed, 3 failed (0.8 bug + 2 DID NOT RAISE).
- After fix + validation: 21 passed.

## Git
- Git: committed "Day 3: if/elif/else branch map; fixed judge_label >= 0.8 bug + input validation (21 passed)" — pushed to origin/study (f648909..22afa54)
