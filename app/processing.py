"""Concurrent backend processing: sequential vs threaded vs asyncio.

Four INDEPENDENT jobs run on a fixed input snapshot. Each job simulates a
two-second I/O wait:
    * sequential / threaded  -> blocking ``time.sleep``
    * asyncio                -> non-blocking ``asyncio.sleep``
Every mode waits for all four jobs before returning.
"""
import asyncio
import time
from concurrent.futures import ThreadPoolExecutor
from typing import Callable

from app import constants as c
from app.grading import calculate_grade

Snapshot = dict
JobResult = dict


# --- Pure result builders (no waiting) ------------------------------------
def _saved(snapshot: Snapshot) -> JobResult:
    return {"job": "save_record", "status": "saved", "student": snapshot["name"]}


def _graded(snapshot: Snapshot) -> JobResult:
    return {"job": "calculate_grade", "status": "done", "grade": calculate_grade(snapshot["mark"])}


def _reported(snapshot: Snapshot) -> JobResult:
    return {
        "job": "prepare_report",
        "status": "done",
        "report": f"Report for {snapshot['name']}: mark {snapshot['mark']}",
    }


def _notified(snapshot: Snapshot) -> JobResult:
    return {"job": "send_notification", "status": "sent", "to": f"{snapshot['name']} (simulated)"}


BUILDERS: tuple[Callable[[Snapshot], JobResult], ...] = (_saved, _graded, _reported, _notified)


# --- Blocking jobs (sequential + threaded) --------------------------------
def _blocking_job(builder: Callable[[Snapshot], JobResult], snapshot: Snapshot, delay: float) -> JobResult:
    time.sleep(delay)  # simulated blocking I/O
    return builder(snapshot)


def run_sequential(snapshot: Snapshot, delay: float = c.JOB_DELAY_SECONDS) -> list[JobResult]:
    """Run the four jobs one after another (expected total: ~4 x delay)."""
    return [_blocking_job(b, snapshot, delay) for b in BUILDERS]


def run_threaded(snapshot: Snapshot, delay: float = c.JOB_DELAY_SECONDS) -> list[JobResult]:
    """Run the four jobs in a thread pool (expected total: ~1 x delay)."""
    with ThreadPoolExecutor(max_workers=len(BUILDERS)) as pool:
        futures = [pool.submit(_blocking_job, b, snapshot, delay) for b in BUILDERS]
        return [f.result() for f in futures]  # waits for all four


# --- Asynchronous jobs ----------------------------------------------------
async def _async_job(builder: Callable[[Snapshot], JobResult], snapshot: Snapshot, delay: float) -> JobResult:
    await asyncio.sleep(delay)  # simulated non-blocking I/O
    return builder(snapshot)


async def _gather_async(snapshot: Snapshot, delay: float) -> list[JobResult]:
    return list(await asyncio.gather(*(_async_job(b, snapshot, delay) for b in BUILDERS)))


def run_asyncio(snapshot: Snapshot, delay: float = c.JOB_DELAY_SECONDS) -> list[JobResult]:
    """Run the four jobs on one asyncio event loop (expected total: ~1 x delay)."""
    return asyncio.run(_gather_async(snapshot, delay))


_RUNNERS: dict[str, Callable[..., list[JobResult]]] = {
    c.MODE_SEQUENTIAL: run_sequential,
    c.MODE_THREADED: run_threaded,
    c.MODE_ASYNCIO: run_asyncio,
}


def run_mode(mode: str, delay: float = c.JOB_DELAY_SECONDS) -> tuple[list[JobResult], float]:
    """Run all jobs in the chosen mode.

    Returns:
        (results, elapsed_seconds) where elapsed is measured on the server.

    Raises:
        ValueError: If ``mode`` is not one of VALID_MODES.
    """
    if mode not in _RUNNERS:
        raise ValueError(c.ERR_BAD_MODE)
    start = time.perf_counter()
    results = _RUNNERS[mode](dict(c.SAMPLE_SNAPSHOT), delay)  # fresh copy of the fixed snapshot
    return results, time.perf_counter() - start
