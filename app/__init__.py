"""Application factory for the Student Management System."""
from http import HTTPStatus

from flask import Flask, jsonify

from app.repository import InMemoryStudentRepository
from app.routes import api
from app.services import StudentService


def create_app() -> Flask:
    """Build and configure a Flask application instance."""
    app = Flask(__name__)
    app.extensions["student_service"] = StudentService(InMemoryStudentRepository())
    app.register_blueprint(api)

    @app.errorhandler(HTTPStatus.NOT_FOUND)
    def _unknown_route(_exc):
        return jsonify({"error": "Resource not found."}), HTTPStatus.NOT_FOUND

    @app.errorhandler(HTTPStatus.METHOD_NOT_ALLOWED)
    def _bad_method(_exc):
        return jsonify({"error": "Method not allowed."}), HTTPStatus.METHOD_NOT_ALLOWED

    return app
