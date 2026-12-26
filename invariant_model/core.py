"""Even invariant, ghost state and model mapping: an offline simulation.

By Aventure Cloud. Fictional, standard library only, nothing is contacted.

Idea being simulated: a type carries an invariant (here: value % 2 == 0)
plus ghost, proof-only state. A clean mathematical model (a natural
number) describes the value. Invalid values are rejected at construction,
and every operation must preserve the invariant or be refused.
"""
from dataclasses import dataclass, field


class InvariantViolation(ValueError):
    """Raised when construction or an operation would break an invariant."""


def even_invariant(n):
    """The invariant predicate: n is a natural number and n % 2 == 0."""
    return isinstance(n, int) and not isinstance(n, bool) and n >= 0 and n % 2 == 0


@dataclass(frozen=True)
class ModelValue:
    """The mathematical model: a natural number (\u2115)."""
    n: int

    def __post_init__(self):
        if not isinstance(self.n, int) or isinstance(self.n, bool) or self.n < 0:
            raise InvariantViolation(f"model value must be a natural number, got {self.n!r}")


@dataclass(frozen=True)
class EvenNumber:
    """A value whose invariant is value % 2 == 0, with ghost proof state.

    _ghost_even stands for proof-only state: in a verified language it
    guides checking and carries no runtime data. Here it is a boolean
    record that the invariant was established at construction.
    """
    value: int
    _ghost_even: bool = field(default=True, repr=False)

    def __post_init__(self):
        if not even_invariant(self.value):
            raise InvariantViolation(
                f"Even invariant broken: {self.value!r} is not an even natural number")
        if self._ghost_even is not True:
            raise InvariantViolation("ghost proof state missing: invariant not established")

    # -- model mapping -------------------------------------------------
    def model(self):
        """Map this value to its mathematical model."""
        return ModelValue(self.value)

    # -- invariant-preserving operations --------------------------------
    def add_even(self, other):
        """Even + Even is Even: preservation holds by construction."""
        if not isinstance(other, EvenNumber):
            raise InvariantViolation("add_even needs another EvenNumber")
        return EvenNumber(self.value + other.value)

    def double(self):
        return EvenNumber(self.value * 2)

    def add_two(self):
        return EvenNumber(self.value + 2)

    def subtract_even(self, other):
        """Refused when the result would leave the natural numbers."""
        if not isinstance(other, EvenNumber):
            raise InvariantViolation("subtract_even needs another EvenNumber")
        if other.value > self.value:
            raise InvariantViolation("result would be negative: outside the model")
        return EvenNumber(self.value - other.value)

    def increment(self):
        """Always refused: +1 breaks evenness. The type says so plainly."""
        raise InvariantViolation("increment breaks the Even invariant (odd result)")

    def half(self):
        """Halving an even number may give an odd number: return a model."""
        return ModelValue(self.value // 2)


def to_model(even):
    if not isinstance(even, EvenNumber):
        raise InvariantViolation("to_model needs an EvenNumber")
    return even.model()


def from_model(model):
    """Build from a model value; odd models are rejected, never rounded."""
    if not isinstance(model, ModelValue):
        raise InvariantViolation("from_model needs a ModelValue")
    return EvenNumber(model.n)  # raises for odd n


@dataclass
class PreservationLog:
    """Records invariant checks before and after each operation."""
    entries: list = field(default_factory=list)

    def record(self, label, before, after, ok):
        self.entries.append({"label": label, "before": before, "after": after, "ok": ok})

    @property
    def all_preserved(self):
        return all(e["ok"] for e in self.entries)


def check_preservation(label, start, operation, log=None):
    """Run operation(start); verify the invariant before and after.

    Returns the result. A refused operation is logged as preserved-by-
    refusal and the InvariantViolation is re-raised for the caller.
    """
    if not even_invariant(start.value):
        raise InvariantViolation("starting value already breaks the invariant")
    try:
        result = operation(start)
    except InvariantViolation:
        if log is not None:
            log.record(label, start.value, None, True)
        raise
    ok = isinstance(result, EvenNumber) and even_invariant(result.value)
    if log is not None:
        log.record(label, start.value, result.value if ok else None, ok)
    if not ok:
        raise InvariantViolation(f"operation {label!r} did not preserve the invariant")
    return result
