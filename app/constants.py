"""Central place for every constant used by the application."""

# --- Student record rules -------------------------------------------------
MIN_MARK: int = 0
MAX_MARK: int = 100
MAX_NAME_LENGTH: int = 100

# --- Grade scale (checked from highest to lowest) -------------------------
# A mark >= the threshold earns the grade. Anything below the lowest
# threshold earns FAILING_GRADE.
GRADE_THRESHOLDS: tuple[tuple[int, str], ...] = (
    (90, "A"),
    (80, "B"),
    (70, "C"),
    (60, "D"),
)
FAILING_GRADE: str = "F"

# --- Concurrency experiment ----------------------------------------------
JOB_DELAY_SECONDS: float = 2.0
MODE_SEQUENTIAL: str = "sequential"
MODE_THREADED: str = "threaded"
MODE_ASYNCIO: str = "asyncio"
VALID_MODES: tuple[str, ...] = (MODE_SEQUENTIAL, MODE_THREADED, MODE_ASYNCIO)

# Fixed input snapshot: no job needs the result of another job.
SAMPLE_SNAPSHOT: dict = {"id": 1001, "name": "Sample Student", "mark": 85}

# --- Error messages -------------------------------------------------------
ERR_INVALID_JSON = "Request body must be valid JSON."
ERR_FIELDS_REQUIRED = "Both 'name' and 'mark' are required."
ERR_NAME_INVALID = f"'name' must be a non-empty string of at most {MAX_NAME_LENGTH} characters."
ERR_MARK_NOT_NUMBER = "'mark' must be a number."
ERR_MARK_RANGE = f"'mark' must be between {MIN_MARK} and {MAX_MARK}."
ERR_NOT_FOUND = "Student not found."
ERR_BAD_MODE = f"Query parameter 'mode' must be one of: {', '.join(VALID_MODES)}."
