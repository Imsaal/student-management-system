"""Record storage: a thread-safe in-memory repository."""
from threading import Lock
from typing import Optional

from app.models import Student


class InMemoryStudentRepository:
    """Stores students in a dict and hands out unique, increasing IDs."""

    def __init__(self) -> None:
        self._students: dict[int, Student] = {}
        self._next_id: int = 1
        self._lock = Lock()

    def add(self, name: str, mark: float) -> Student:
        """Create a student with a new unique ID and store it."""
        with self._lock:
            student = Student(id=self._next_id, name=name, mark=mark)
            self._students[student.id] = student
            self._next_id += 1
            return student

    def list_all(self) -> list[Student]:
        """Return all students ordered by ID."""
        with self._lock:
            return [self._students[i] for i in sorted(self._students)]

    def get(self, student_id: int) -> Optional[Student]:
        """Return the student with this ID, or None."""
        with self._lock:
            return self._students.get(student_id)

    def update(self, student_id: int, name: str, mark: float) -> Optional[Student]:
        """Overwrite name and mark of an existing student; None if missing."""
        with self._lock:
            student = self._students.get(student_id)
            if student is None:
                return None
            student.name, student.mark = name, mark
            return student

    def delete(self, student_id: int) -> bool:
        """Remove a student; return True if something was removed."""
        with self._lock:
            return self._students.pop(student_id, None) is not None
