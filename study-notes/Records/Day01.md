# Day 1 — Setup + pytest output anatomy (Plan v5)
- Dates: started 2026-11-16 (first build, not studied); restarted and done 2026-12-16
- Files: C:\Users\oclai\GitProjects\12162026\ (discount.py, test_discount.py, coupons.json)

## 2026-12-16
### Main hands-on
- Ran pytest on her machine: `python` not found (Microsoft Store alias) → `py -m pytest -q` works.
- First run: `1 failed, 2 passed, 1 error` (`..FE`).
- Read the output: `.` PASSED, `F` FAILED (assert false), `E` ERROR (fixture/setup crashed, test never ran); read E lines bottom-up; `>` marks the failing line.
- Fixed the ERROR by adding coupons.json; learned the open() path is relative to where pytest runs, and the `Path(__file__).parent / "coupons.json"` fix.
- Fixed the FAILED test: `>` 50 → `>=` 50 (boundary bug). Target result: 4 passed.

### Interview Q&A
- What is hallucination? Two main types: **factuality** (wrong about the world) and **faithfulness** (not supported by the given source). Faithfulness subtypes: **intrinsic** (contradicts the source) and **extrinsic** (adds unsupported info, even if true). Industry term for faithfulness: **groundedness**.

### Tests written
- None new (read and fixed the 4 provided tests).

### Model answers learned
- "test_shipping_exactly_50 failed: expected 0, got 5, at line 15. Root cause is a boundary bug: `>` instead of `>=`. The ERROR is separate: the fixture is missing coupons.json, a setup issue, not a product bug."
- Fixture = reusable test setup; pytest injects it by parameter name; a fixture crash shows as ERROR.
- Python not found = environment issue (PATH / Store alias), not a test failure.

### Terms learned
- fixture, decorator (`@`), `__file__`, `Path` (class) vs `path` (variable), built-in vs imported names (`open()` is built-in), standard library vs third-party package, regex (pattern for matching text; checks format, not meaning).

### After "done" (same evening)
- Re-ran: `3 passed, 1 error` → boundary fix and Path(__file__) fix worked; ERROR was the file saved as `coupons.json.txt` (Notepad + hidden extensions). Fix: `Rename-Item coupons.json.txt coupons.json`.
- Learned: turn on File name extensions (applies to all folders); create JSON in VS Code or `Set-Content`; Notepad needs "All Files" or the name in quotes; JSON rules (double quotes, no trailing comma, no comments); check with `dir`.

### Weak spots
- Where names come from (built-in vs module) and class vs variable naming.
- Compare the exact path in a FileNotFoundError with the real file name.
- Lost track of the two-part day structure (hands-on vs Interview Q&A) → label parts clearly.

### Answer key
- `..FE` → 2 passed, 1 failed (test_shipping_exactly_50: assert 5 == 0), 1 error (test_coupon_loaded: FileNotFoundError coupons.json).
- Fixes: create coupons.json `{"SAVE10": 10}`; change `if subtotal > 50:` to `if subtotal >= 50:` → 4 passed.

Done when: **Done**
