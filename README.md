# Jagadish-rattle-invariant-model-lab

By Aventure Cloud

## Invariant and Model: A Type That Cannot Hold a Bad Value

An offline simulation of the invariant-and-model idea from verified
programming. An `EvenNumber` carries the invariant `value % 2 == 0`, ghost
proof-only state recording that the invariant was established, and a clean
mathematical model (a natural number). Odd or negative construction is
rejected, operations either preserve the invariant or are refused, and a
preservation log records every check.

All data is fictional and offline. Standard library only; no keys, no live
services, nothing is contacted or changed.

## Run it

```bash
python3 scripts/demo.py
python3 scripts/eval_gate.py
uv run --with pytest python -m pytest -q
```

## Layout

- `invariant_model/core.py` — Even invariant, ghost state, model mapping, preservation checks
- `tests/test_core.py` — the test suite
- `scripts/demo.py` — runnable demonstration
- `scripts/eval_gate.py` — evaluation gate (prints PASS only when every check holds)

## Honest limits

This is a simulation, not Rattle. It checks invariants at runtime in
Python; it does not prove anything at compile time, the ghost field is a
plain boolean rather than erased proof state, and the model is a wrapper
rather than a mathematical specification checked by a verifier. The value
is the shape of the idea: invalid values cannot be constructed, and every
operation answers for the invariant.
