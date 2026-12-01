"""Input validation shared by the grading logic and the student service."""
from typing import Any

from app import constants as c


class ValidationError(ValueError):
    """Raised when user supplied data breaks a rule of the student record."""


def validate_name(name: Any) -> str:
    """Return the trimmed name or raise ValidationError if it is invalid."""
    if not isinstance(name, str):
        raise ValidationError(c.ERR_NAME_INVALID)
    cleaned = name.strip()
    if not cleaned or len(cleaned) > c.MAX_NAME_LENGTH:
        raise ValidationError(c.ERR_NAME_INVALID)
    return cleaned


def validate_mark(mark: Any) -> float:
    """Return the mark if it is a number in [MIN_MARK, MAX_MARK].

    Booleans are rejected even though ``bool`` is a subclass of ``int``.
    """
    if isinstance(mark, bool) or not isinstance(mark, (int, float)):
        raise ValidationError(c.ERR_MARK_NOT_NUMBER)
    if mark != mark or not c.MIN_MARK <= mark <= c.MAX_MARK:  # mark != mark -> NaN
        raise ValidationError(c.ERR_MARK_RANGE)
    return mark
