"""Data model for a student record."""
from dataclasses import dataclass

from app.grading import calculate_grade


@dataclass
class Student:
    """A single student record."""

    id: int
    name: str
    mark: float

    @property
    def grade(self) -> str:
        """Letter grade derived from the mark."""
        return calculate_grade(self.mark)

    def to_dict(self) -> dict:
        """Return the JSON-serialisable representation of the record."""
        return {"id": self.id, "name": self.name, "mark": self.mark, "grade": self.grade}
