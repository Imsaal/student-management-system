"""Tests for the sequential / threaded / asyncio processing modes.

A short delay is used so the suite stays fast; the 2-second delay is only
used in the real experiment (see scripts/run_experiment.py).
"""
import unittest

from app import constants as c
from app import create_app
from app.processing import run_asyncio, run_mode, run_sequential, run_threaded

DELAY = 0.2
EXPECTED_JOBS = {"save_record", "calculate_grade", "prepare_report", "send_notification"}


class TestProcessingModes(unittest.TestCase):
    def test_every_mode_returns_all_four_jobs(self):
        for runner in (run_sequential, run_threaded, run_asyncio):
            with self.subTest(runner=runner.__name__):
                results = runner(dict(c.SAMPLE_SNAPSHOT), DELAY)
                self.assertEqual({r["job"] for r in results}, EXPECTED_JOBS)

    def test_grade_job_uses_snapshot_mark(self):
        results = run_asyncio({"name": "Z", "mark": 95}, 0.01)
        grade = next(r for r in results if r["job"] == "calculate_grade")
        self.assertEqual(grade["grade"], "A")

    def test_sequential_takes_about_four_delays(self):
        _, elapsed = run_mode(c.MODE_SEQUENTIAL, DELAY)
        self.assertGreaterEqual(elapsed, 4 * DELAY)

    def test_threaded_and_asyncio_overlap_the_waiting(self):
        for mode in (c.MODE_THREADED, c.MODE_ASYNCIO):
            with self.subTest(mode=mode):
                _, elapsed = run_mode(mode, DELAY)
                self.assertGreaterEqual(elapsed, DELAY)
                self.assertLess(elapsed, 2 * DELAY)

    def test_unknown_mode_raises(self):
        with self.assertRaises(ValueError):
            run_mode("parallel", DELAY)


class TestProcessEndpoint(unittest.TestCase):
    def setUp(self):
        self.client = create_app().test_client()

    def test_invalid_or_missing_mode_returns_400(self):
        self.assertEqual(self.client.get("/process?mode=banana").status_code, 400)
        self.assertEqual(self.client.get("/process").status_code, 400)


if __name__ == "__main__":
    unittest.main()
