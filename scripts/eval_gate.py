"""Evaluation gate. By Aventure Cloud. Prints PASS only if every check holds."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from invariant_model import (EvenNumber, InvariantViolation, ModelValue,
                             PreservationLog, check_preservation, even_invariant,
                             from_model, to_model)

def rejected(fn):
    try:
        fn(); return False
    except InvariantViolation:
        return True

def main():
    log = PreservationLog()
    checks = [
        ("even constructs", EvenNumber(0).value == 0),
        ("odd rejected", rejected(lambda: EvenNumber(3))),
        ("negative rejected", rejected(lambda: EvenNumber(-2))),
        ("ghost required", rejected(lambda: EvenNumber(4, _ghost_even=False))),
        ("model round trip", from_model(to_model(EvenNumber(14))).value == 14),
        ("odd model rejected", rejected(lambda: from_model(ModelValue(5)))),
        ("add_even preserves", even_invariant(EvenNumber(4).add_even(EvenNumber(8)).value)),
        ("increment refused", rejected(lambda: EvenNumber(4).increment())),
        ("preservation checked",
         check_preservation("double", EvenNumber(6), lambda e: e.double(), log).value == 12
         and log.all_preserved),
    ]
    for name, ok in checks:
        print(("ok  " if ok else "FAIL"), name)
    if all(ok for _, ok in checks):
        print("PASS"); return 0
    print("FAIL"); return 1

if __name__ == "__main__":
    raise SystemExit(main())
