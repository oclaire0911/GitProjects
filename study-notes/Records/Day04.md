# Day 04 — Python reading 3: for / while, range(), hand-trace, off-by-one

- Calendar date: 2026-12-22 (Tue)
- Date folder: C:\Users\oclai\GitProjects\12222026\ (loops.py, test_loops.py)
- Done when: Trace a loop on paper and match pytest result — **Done** (trace sum_to(5) = 10 matched `assert 10 == 15`)
- Part 2 (Interview Q&A) and Part 3 (ISO bite #1) NOT done today — carried over to Day 5 at Claire's request.

## Main hands-on
- Read loops.py (sum_to, count_passes, first_failure, countdown) in reading-only mode; hand-traced each loop.
- Found the planted bug: sum_to uses `range(1, n)` → stop value excluded → off-by-one (sum_to(5) = 10, expected 15). Fix: `range(1, n + 1)`.
- First thought n=0 needed an `if`; learned range(1, 1) is EMPTY (no error) → loop runs 0 times → returns 0. Extra branch not needed.
- count_passes: no bug; traced boundary 0.8 counted via `>=`.
- first_failure: traced while loop (returns 2); empty list → -1; deleting `i += 1` → infinite loop only when results[0] is "pass" (a test with "fail" at index 0 would not catch it) → pytest-timeout.
- countdown: traced [3, 2, 1]; learned append() adds one element per call (not concatenation); `n >= 0` would be off-by-one ([3, 2, 1, 0]).
- Predicted the run before executing: 1 failed, 6 passed — matched exactly (red before green ✅).
- Listed missing cases for every function herself; verified surprises: count_passes([True]) counts True (bool is a subclass of int); first_failure("fail") returned -1 (string is iterable); countdown(2.5) → [2.5, 1.5, 0.5]; sum_to(2.5) → TypeError from range.
- Added input validation (spec changes, beyond the bug fix): reject bool, TypeError for wrong type, ValueError for negatives; first_failure normalizes case/whitespace with strip().lower(), rejects typos with ValueError, wraps a bare string with [results].
- Second run: 1 failed, 19 passed — `list("fali")` split the string into characters; test expectation (== 0 for a typo) was also wrong → fixed both.
- Final run: **20 passed**.

## Interview Q&A
- Carried over to Day 5: "How would you pick a golden set from 1,000 production samples?" (stratified sampling). Answer was given; not yet practiced out loud.

## ISO bite
- #1 ISO 8601 — why a standard + YYYY-MM-DD. Presented; quick check (is `2026-2-5` valid?) not yet answered → carried over to Day 5.

## Tests written (by Claire, test_loops.py)
- Original 7 + boundary/negative tests for sum_to (bool, float, negative), count_passes (bool), first_failure (case, typo, string input, non-str items) → 20 tests, all passing.

## Model answers learned
- Off-by-one: range() excludes the stop value; minimal fix range(1, n + 1); empty range = zero iterations, no special case.
- Linear search, O(n); binary search needs sorted data.
- pytest-timeout turns a hang into a fast failure instead of a stuck CI job.
- raise vs return for errors; check bool BEFORE int (bool is a subclass of int).
- TypeError (wrong type) vs ValueError (bad value); error message must match the rule it enforces.
- Normalize (case/whitespace via strip().lower()) vs validate (reject typos); keep raw `item` for the error message, normalized `value` for comparison.
- Guard first: isinstance check before calling string methods (else AttributeError).
- Module-level UPPERCASE constant (PEP 8) as single source of truth.
- Invisible Unicode: non-breaking space is stripped; zero-width space, BOM (Excel CSV → read with utf-8-sig), full-width letters are not.
- list.append()/sort() mutate in place and return None — never assign their result; wrap with [results], not list(results).
- When a test fails, check both the code and the test oracle.

## Ideal order (walkthrough given today)
1. README → numbered requirements  2. Test conditions + open questions  3. Traceability table (R1 ❌ range excludes n)  4. Hand-trace sum_to(5) = 10  5. Map tests, predict "1 failed, 6 passed"  6. Run red, read `assert 10 == 15` at line 5  7. Minimal one-line fix  8. Run green (7 passed)  9. git diff + separate fix commit  10. Boundary/edge tests  11. Negative tests red first, flagged as spec changes, separate commit  12. Coverage (--cov, term-missing)  13. 3-sentence close-out (coverage, bugs found, untested/open).

## Weak spots
- Skipped a written requirements list (Step 1) and a separate commit for the bug fix (mixed fix + validation).
- Expected value in a test contradicted her own rule (typo test asserted == 0).
- `list(str)` vs `[str]`; `[].append(x)` returns None.
- Error message wording ("it is a f") — use {item!r} and the index.
- Still open: validate whole list before the early return? empty / whitespace-only strings; scores outside 0–1.

## Answer key
- Original run: 1 failed, 6 passed (test_sum_to_five: assert 10 == 15, test_loops.py:5).
- Mid run: 1 failed, 19 passed (test_first_failure_char_fail: ValueError at loops.py:46).
- Final run: 20 passed.

## Git
- Pending: commit + push of 12222026\ and study-notes (Day 4).
