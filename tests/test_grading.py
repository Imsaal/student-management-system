"""Unit tests for grade calculation.

Grade thresholds under test:
    A >= 90, B >= 80, C >= 70, D >= 60, F < 60  (valid marks are 0-100)
"""
import unittest

from app.grading import calculate_grade
from app.validation import ValidationError


class TestNormalValues(unittest.TestCase):
    def test_typical_marks_map_to_expected_grades(self):
        cases = {95: "A", 85: "B", 75: "C", 65: "D", 30: "F"}
        for mark, expected in cases.items():
            with self.subTest(mark=mark):
                self.assertEqual(calculate_grade(mark), expected)

    def test_float_marks_are_supported(self):
        self.assertEqual(calculate_grade(89.5), "B")
        self.assertEqual(calculate_grade(59.99), "F")


class TestBoundaryValues(unittest.TestCase):
    def test_lowest_and_highest_valid_marks(self):
        self.assertEqual(calculate_grade(0), "F")
        self.assertEqual(calculate_grade(100), "A")

    def test_each_threshold_belongs_to_the_higher_grade(self):
        for mark, expected in [(90, "A"), (80, "B"), (70, "C"), (60, "D")]:
            with self.subTest(mark=mark):
                self.assertEqual(calculate_grade(mark), expected)

    def test_one_below_each_threshold_drops_a_grade(self):
        for mark, expected in [(89, "B"), (79, "C"), (69, "D"), (59, "F")]:
            with self.subTest(mark=mark):
                self.assertEqual(calculate_grade(mark), expected)


class TestInvalidValues(unittest.TestCase):
    def test_out_of_range_marks_raise_value_error(self):
        for mark in (-1, -0.01, 100.01, 101, 1000):
            with self.subTest(mark=mark):
                with self.assertRaises(ValueError):
                    calculate_grade(mark)

    def test_non_numeric_marks_raise_validation_error(self):
        for mark in ("85", None, [90], {"mark": 90}, True, False):
            with self.subTest(mark=mark):
                with self.assertRaises(ValidationError):
                    calculate_grade(mark)

    def test_nan_is_rejected(self):
        with self.assertRaises(ValidationError):
            calculate_grade(float("nan"))


if __name__ == "__main__":
    unittest.main()
