# Study Python — History

5 PM summaries, newest first. Each entry: lesson covered, bug(s) found, tests written, weak spots, plan adjustment for next session.

## Summary
- Sessions logged: 6
- Plan v5 (day-based): days completed 3; current day 4 (not built); mode daily
- Study files saved by date in C:\Users\oclai\GitProjects\MMDDYYYY\; Git branch `study` pushed to GitHub
- Last entry: 2026-12-18

## Entries
### 2026-12-18 (Fri) — Day 3 done
- Mapped all 12 if/elif/else branches; found the 4 untested (freight, review, P2, P3) and the `> 0.8` boundary bug. Spotted an ambiguous range in my summary.
- Wrote 12 new tests (boundaries + negative: None, strings, typo severity, non-bool); read `DID NOT RAISE` as a spec gap (xfail). Fixed `>=`, added validation → 21 passed.
- Learned parameter vs argument, default parameters, BVA both sides, ValueError vs TypeError, minimal fix vs scope creep. Q&A: rubric, pass/fail vs 1–5, pairwise.
- Weak spots: "returns false" (say expected/got/line), `=<`, skipped the red run before fixing.
- Done when: **Done**
- Next session: Day 4 (loops/off-by-one). Run red BEFORE fixing; state each failure as "expected X, got Y, line N"; fix only the bug and list extras as recommendations.
### 2026-12-17 (Thu) — Day 2 done
- Predicted 4/5 tests; missed `"5" * 1` (string repetition → str). Read the failure (`assert '5' == 5`, quotes = str), fixed with int(text) → 5 passed.
- Learned types, == vs is, isinstance, pytest.approx, int() limits, happy path vs negative coverage, generator expressions.
- Q&A: entity extraction / slot filling — normalization, precision & recall per entity type, ambiguous dates, missing entities.
- Fixed VS Code Pylance ("int is not defined") by reinstalling. Set up Git: branch `study` pushed; old branches deleted.
- Done when: **Done**
- Next session: Day 3 (if/elif/else). Predict TYPE as well as value for each return; include one negative test per function.
### 2026-12-16 (Wed) — Day 1 done (Plan v5 restart)
- Ran pytest on her own machine for the first time (`py -m pytest -q`; `python` hit the Store alias). Read `..FE`: PASSED / FAILED / ERROR.
- Explained the failure as expected 0, got 5, line 15: boundary bug `>` vs `>=`. Fixed the ERROR (missing coupons.json) and learned paths are relative to where pytest runs.
- Learned: fixture, decorator, `__file__`, Path vs path, built-in vs imported, regex (definition). Q&A: hallucination (factuality vs faithfulness; intrinsic vs extrinsic; groundedness).
- Evening: `3 passed, 1 error` — the ERROR was `coupons.json.txt` (hidden extension); learned to show extensions and create JSON in VS Code.
- Weak spots: where names come from; class vs variable naming; needs the two parts of each day labeled.
- Done when: **Done**
- Next session: Day 2, label Part 1 (hands-on) and Part 2 (Q&A); brief, answer-first; start with a 2-min "where does each name come from?" check on the imports.
### 2026-11-09 (Mon) — Plan v4 kickoff
- Read the shopping cart module + tests and predicted 4/5 results right. The miss: called a fixture exception FAIL; it's ERROR.
- Found the discount bug (/10 → /100) on her own, plus the -1.5 test-data bug in the fixture.
- Learned dict.get(key, default), dict.values(), fixtures, pytest.raises.
- Not done: running pytest on her machine (not confirmed), AIF diagnostic + booking, hallucination Q&A.
- Done when: **Partial**. Failure cause explained, but not yet as one "expected/got/line" sentence from real output.
- Next session: 15-min warm-up (run pytest, say FAILED vs ERROR out loud, write one pytest.raises), then Tue Python reading 1. Fit in the AIF diagnostic + booking.
### 2026-09-30 (Wed)
- Grade checker: found 3/3 planted bugs (`>=` at 90, `and`→`or` range check, D not passing) + NaN spec gap (xfail)
- 23 parametrized tests (22 passed, 1 xfailed), red → green confirmed, 100% coverage
- Git end-to-end in a local repo: commit original → fix branch → 3-line diff → merge
- Weak spots: tests that can't fail (try/except pass, truthy assert), double-negative assert, multi-assert tests, vague commit messages
- Not done: close-out (step 10), col F hands-on (`describe()`), AI Evaluator hour (tokens/context/randomness), AIF D1
- Next session: start with 10-min close-out + "can this test fail?" check on every test; carry over AI Evaluator tokens/context/randomness before prompt basics
### 2026-09-28 (Mon)
- Calculator: found 2/2 planted bugs + bool edge case; 18 tests across happy/edge/unhappy paths
- Learned traceability table, partitions, boundaries, pytest.raises, assumption labeling
- Next session: practice red → green order (run new tests on original code before fixing); name tests by expected behavior

