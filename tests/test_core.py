import pytest
from invariant_model import (EvenNumber, InvariantViolation, ModelValue,
                             PreservationLog, check_preservation,
                             even_invariant, from_model, to_model)

def test_zero_is_even():
    assert EvenNumber(0).value == 0

def test_positive_even_constructs():
    assert EvenNumber(42).value == 42

def test_odd_construction_rejected():
    with pytest.raises(InvariantViolation):
        EvenNumber(7)

def test_negative_construction_rejected():
    with pytest.raises(InvariantViolation):
        EvenNumber(-4)

def test_bool_construction_rejected():
    with pytest.raises(InvariantViolation):
        EvenNumber(True)

def test_missing_ghost_state_rejected():
    with pytest.raises(InvariantViolation):
        EvenNumber(4, _ghost_even=False)

def test_invariant_predicate():
    assert even_invariant(10) and not even_invariant(10.0)
    assert not even_invariant(3) and not even_invariant(-2)

def test_model_mapping():
    assert to_model(EvenNumber(8)) == ModelValue(8)

def test_from_even_model():
    assert from_model(ModelValue(12)).value == 12

def test_from_odd_model_rejected_not_rounded():
    with pytest.raises(InvariantViolation):
        from_model(ModelValue(9))

def test_model_rejects_negative():
    with pytest.raises(InvariantViolation):
        ModelValue(-1)

def test_round_trip_model():
    e = EvenNumber(20)
    assert from_model(to_model(e)) == e

def test_add_even_preserves():
    assert EvenNumber(4).add_even(EvenNumber(6)).value == 10

def test_add_even_rejects_plain_int():
    with pytest.raises(InvariantViolation):
        EvenNumber(4).add_even(6)

def test_double_and_add_two_preserve():
    assert EvenNumber(5 * 2).double().value == 20
    assert EvenNumber(10).add_two().value == 12

def test_subtract_even_preserves():
    assert EvenNumber(10).subtract_even(EvenNumber(4)).value == 6

def test_subtract_below_zero_refused():
    with pytest.raises(InvariantViolation):
        EvenNumber(4).subtract_even(EvenNumber(10))

def test_increment_always_refused():
    with pytest.raises(InvariantViolation):
        EvenNumber(4).increment()

def test_half_returns_model_not_even():
    assert EvenNumber(6).half() == ModelValue(3)

def test_preservation_log_records_checks():
    log = PreservationLog()
    out = check_preservation("add_two", EvenNumber(4), lambda e: e.add_two(), log)
    assert out.value == 6 and log.all_preserved and len(log.entries) == 1

def test_preservation_refusal_is_logged_and_raised():
    log = PreservationLog()
    with pytest.raises(InvariantViolation):
        check_preservation("increment", EvenNumber(4), lambda e: e.increment(), log)
    assert log.all_preserved and log.entries[0]["after"] is None

def test_immutability():
    e = EvenNumber(4)
    with pytest.raises(Exception):
        e.value = 5
