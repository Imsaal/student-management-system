"""HTTP layer only: parse the request, call a service, return JSON."""
from http import HTTPStatus

from flask import Blueprint, current_app, jsonify, render_template, request

from app import constants as c
from app.processing import run_mode
from app.services import StudentNotFoundError, StudentService
from app.validation import ValidationError

api = Blueprint("api", __name__)


def _service() -> StudentService:
    return current_app.extensions["student_service"]


def _error(message: str, status: HTTPStatus):
    return jsonify({"error": message}), status


@api.get("/")
def index():
    """Serve the browser page."""
    return render_template("index.html")


@api.get("/students")
def list_students():
    """List all student records."""
    return jsonify([s.to_dict() for s in _service().list_students()]), HTTPStatus.OK


@api.post("/students")
def create_student():
    """Create a student record."""
    student = _service().create(request.get_json(silent=True))
    return jsonify(student.to_dict()), HTTPStatus.CREATED


@api.get("/students/<int:student_id>")
def get_student(student_id: int):
    """Return a single student record."""
    return jsonify(_service().get(student_id).to_dict()), HTTPStatus.OK


@api.put("/students/<int:student_id>")
def update_student(student_id: int):
    """Replace name and mark of a student record."""
    student = _service().update(student_id, request.get_json(silent=True))
    return jsonify(student.to_dict()), HTTPStatus.OK


@api.delete("/students/<int:student_id>")
def delete_student(student_id: int):
    """Delete a student record."""
    _service().delete(student_id)
    return jsonify({"message": "Student deleted.", "id": student_id}), HTTPStatus.OK


@api.get("/process")
def process():
    """Run the four simulated jobs in the mode given by ?mode=."""
    mode = request.args.get("mode", "")
    try:
        results, elapsed = run_mode(mode)
    except ValueError:
        return _error(c.ERR_BAD_MODE, HTTPStatus.BAD_REQUEST)
    return jsonify(
        {
            "mode": mode,
            "jobs_completed": len(results),
            "elapsed_seconds": round(elapsed, 3),
            "results": results,
        }
    ), HTTPStatus.OK


@api.errorhandler(ValidationError)
def handle_validation_error(exc: ValidationError):
    return _error(str(exc), HTTPStatus.BAD_REQUEST)


@api.errorhandler(StudentNotFoundError)
def handle_not_found(exc: StudentNotFoundError):
    return _error(str(exc), HTTPStatus.NOT_FOUND)
