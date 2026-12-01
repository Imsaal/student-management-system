"""Business logic for student records (no Flask code in here)."""
from typing import Any, Mapping

from app import constants as c
from app.models import Student
from app.repository import InMemoryStudentRepository
from app.validation import ValidationError, validate_mark, validate_name


class StudentNotFoundError(LookupError):
    """Raised when a student ID does not exist."""


def parse_student_payload(payload: Any) -> tuple[str, float]:
    """Validate a request body and return the cleaned (name, mark).

    Raises:
        ValidationError: If the body is not a JSON object or a field is bad.
    """
    if not isinstance(payload, Mapping):
        raise ValidationError(c.ERR_INVALID_JSON)
    if "name" not in payload or "mark" not in payload:
        raise ValidationError(c.ERR_FIELDS_REQUIRED)
    return validate_name(payload["name"]), validate_mark(payload["mark"])


class StudentService:
    """Create, read, update and delete student records."""

    def __init__(self, repository: InMemoryStudentRepository) -> None:
        self._repo = repository

    def create(self, payload: Any) -> Student:
        """Validate the payload and store a new student."""
        name, mark = parse_student_payload(payload)
        return self._repo.add(name, mark)

    def list_students(self) -> list[Student]:
        """Return every student."""
        return self._repo.list_all()

    def get(self, student_id: int) -> Student:
        """Return one student or raise StudentNotFoundError."""
        student = self._repo.get(student_id)
        if student is None:
            raise StudentNotFoundError(c.ERR_NOT_FOUND)
        return student

    def update(self, student_id: int, payload: Any) -> Student:
        """Validate the payload and update an existing student."""
        self.get(student_id)  # 404 takes priority over 400
        name, mark = parse_student_payload(payload)
        updated = self._repo.update(student_id, name, mark)
        if updated is None:  # deleted by another request in between
            raise StudentNotFoundError(c.ERR_NOT_FOUND)
        return updated

    def delete(self, student_id: int) -> None:
        """Delete a student or raise StudentNotFoundError."""
        if not self._repo.delete(student_id):
            raise StudentNotFoundError(c.ERR_NOT_FOUND)
