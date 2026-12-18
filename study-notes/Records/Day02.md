# Day 2 — Python reading 1: variables, types, == vs is (Plan v5)
- Date: 2026-12-17 (started and done)
- Files: C:\Users\oclai\GitProjects\12172026\ (basics.py, test_basics.py)

## Main hands-on
- Predicted 5 tests before running: 4/5 right. Missed test_parse_qty: `"5" * 1` returns the str "5" (string repetition), so `assert '5' == 5` fails.
- Ran `py -m pytest -q`: 1 failed, 4 passed. Read the failure bottom-up (summary → FAILED test::name → line 24 → `+ where '5' = parse_qty('5')` → `assert '5' == 5`; quotes = str).
- Fixed: `return int(text)` → 5 passed (red → green).
- Classified the bug: type-conversion defect (silent; no crash).
- VS Code: Pylance showed "int is not defined" (and str) though pytest passed → damaged Pylance install; fixed by reinstalling Pylance. Lesson: terminal/pytest is the source of truth, not the editor.

## Interview Q&A
- What is an entity / how do you test entity extraction? Entity = specific value to extract (date, time, name, ID); industry term **slot filling**. Labeled golden set; **exact match after normalization**; **precision and recall per entity type**; edge cases: ambiguous dates (ask a clarifying question), missing entities (return null, don't invent = hallucination).

## Tests written
- Optional negative test shown: `pytest.raises(ValueError)` for `parse_qty("abc")`.
- Examples studied: value + type assert (`isinstance`), float assert with `pytest.approx`.

## Model answers learned
- "test_parse_qty failed at line 24: expected the int 5, got the string '5'. Type-conversion defect: `text * 1` repeats the string instead of converting it."
- "The original suite was happy-path only (positive tests) — no negative coverage."
- `pytest.approx` only for float math; exact `==` for int/str/IDs; money as rounded values or integer cents.

## Terms learned
- int / float / str / bool / list; `==` (value) vs `is` (same object); `0.0 == 0` True, `"5" == 5` False (no error); `isinstance`; `pytest.approx`, float rounding (0.1+0.2); `int()` accepts whole-number text only (ValueError otherwise; `int(5.9)` truncates); `assert` is a built-in keyword, pytest adds assertion rewriting; happy path / positive vs negative vs edge vs boundary; normalization (ISO 8601 dates, 24h time, digits-only phone); generator expression `"".join(ch for ch in text if ch.isdigit())`; precision vs recall.
- Git: branch, add, status, commit -m, push -u (upstream), .gitignore, LF/CRLF warnings, deleting remote branches.

## Weak spots
- String operators (`*` repeats text) → predict types, not just values.
- Reading one-line loops (generator expressions) — read middle → end → start.

## Answer key
- total_items(2,3)=5 PASS · label(3)="3 items" PASS · is_free(0.0)=True PASS · same_list(cart1,cart2)=False PASS · parse_qty("5")="5" FAIL → fix int(text).

## Git
- Study branch `study` created and pushed to github.com/oclaire0911/GitProjects (Day 1–2 initial commit). Old branches claireOh_09172026 and dev deleted.
- Git: committed and pushed "Day 2: Python types, == vs is; fixed parse_qty type bug (5 passed)" (confirmed 2026-12-18).

Done when: **Done**
