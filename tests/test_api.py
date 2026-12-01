"""Integration tests for the JSON API using Flask's test client."""
import unittest

from app import create_app


class StudentApiTests(unittest.TestCase):
    def setUp(self):
        self.client = create_app().test_client()

    def _create(self, name="Ali", mark=85):
        return self.client.post("/students", json={"name": name, "mark": mark})

    def test_list_starts_empty(self):
        res = self.client.get("/students")
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.get_json(), [])

    def test_post_creates_student_with_unique_ids(self):
        first, second = self._create("Ali", 85), self._create("Sara", 92)
        self.assertEqual(first.status_code, 201)
        self.assertEqual(first.get_json(), {"id": 1, "name": "Ali", "mark": 85, "grade": "B"})
        self.assertEqual(second.get_json()["id"], 2)

    def test_post_rejects_invalid_input(self):
        bad_bodies = [
            {},
            {"name": "Ali"},
            {"name": "", "mark": 50},
            {"name": "Ali", "mark": "high"},
            {"name": "Ali", "mark": -5},
            {"name": "Ali", "mark": 101},
            {"name": "Ali", "mark": True},
        ]
        for body in bad_bodies:
            with self.subTest(body=body):
                res = self.client.post("/students", json=body)
                self.assertEqual(res.status_code, 400)
                self.assertIn("error", res.get_json())

    def test_post_rejects_non_json_body(self):
        res = self.client.post("/students", data="not json", content_type="text/plain")
        self.assertEqual(res.status_code, 400)

    def test_put_updates_student(self):
        self._create()
        res = self.client.put("/students/1", json={"name": "Ali Khan", "mark": 95})
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.get_json(), {"id": 1, "name": "Ali Khan", "mark": 95, "grade": "A"})

    def test_put_missing_student_returns_404(self):
        res = self.client.put("/students/99", json={"name": "X", "mark": 50})
        self.assertEqual(res.status_code, 404)

    def test_put_invalid_input_returns_400(self):
        self._create()
        res = self.client.put("/students/1", json={"name": "Ali", "mark": 500})
        self.assertEqual(res.status_code, 400)

    def test_delete_removes_student(self):
        self._create()
        res = self.client.delete("/students/1")
        self.assertEqual(res.status_code, 200)
        self.assertEqual(self.client.get("/students").get_json(), [])

    def test_delete_missing_student_returns_404(self):
        res = self.client.delete("/students/99")
        self.assertEqual(res.status_code, 404)
        self.assertEqual(res.get_json(), {"error": "Student not found."})

    def test_ids_are_not_reused_after_delete(self):
        self._create("A")
        self.client.delete("/students/1")
        self.assertEqual(self._create("B").get_json()["id"], 2)


if __name__ == "__main__":
    unittest.main()
