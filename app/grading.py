"""Grade calculation (pure function, easy to unit test).

Grade scale
-----------
    90 - 100  -> A
    80 - 89.x -> B
    70 - 79.x -> C
    60 - 69.x -> D
     0 - 59.x -> F
"""
from app import constants as c
from app.validation import validate_mark


def calculate_grade(mark: float) -> str:
    """Convert a numeric mark (0-100) to a letter grade.

    Args:
        mark: Numeric mark between MIN_MARK and MAX_MARK inclusive.

    Returns:
        One of "A", "B", "C", "D" or "F".

    Raises:
        ValidationError: If the mark is not a number or is outside 0-100.
    """
    validate_mark(mark)
    for threshold, grade in c.GRADE_THRESHOLDS:
        if mark >= threshold:
            return grade
    return c.FAILING_GRADE
