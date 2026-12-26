"""Demo: Even invariant, ghost state and model mapping. By Aventure Cloud."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from invariant_model import (EvenNumber, InvariantViolation, ModelValue,
                             PreservationLog, check_preservation, from_model, to_model)

def main():
    log = PreservationLog()
    start = EvenNumber(10)
    print("start:", start.value, "model:", to_model(start))
    out = check_preservation("add_even 6", start, lambda e: e.add_even(EvenNumber(6)), log)
    print("after add_even 6:", out.value)
    out = check_preservation("double", out, lambda e: e.double(), log)
    print("after double:", out.value)
    for label, fn in [("construct 7", lambda: EvenNumber(7)),
                      ("increment", lambda: start.increment()),
                      ("from odd model 9", lambda: from_model(ModelValue(9)))]:
        try:
            fn(); print(label, "-> NOT rejected (unexpected)")
        except InvariantViolation as exc:
            print(label, "-> rejected:", exc)
    print("preservation log:", log.entries)
    print("all preserved:", log.all_preserved)

if __name__ == "__main__":
    main()
