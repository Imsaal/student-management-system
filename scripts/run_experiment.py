"""Call GET /process three times per mode and print the timing table.

Start the server first (python run.py), then in another terminal:
    python scripts/run_experiment.py
Uses only the standard library. The elapsed time is the SERVER-side time that
the endpoint reports in its JSON response.
"""
import json
import statistics
import urllib.request

BASE_URL = "http://127.0.0.1:5000"
MODES = ("sequential", "threaded", "asyncio")
RUNS = 3

rows = {}
for mode in MODES:
    times = []
    for _ in range(RUNS):
        with urllib.request.urlopen(f"{BASE_URL}/process?mode={mode}") as res:
            times.append(json.load(res)["elapsed_seconds"])
    rows[mode] = times

print(f"{'Mode':<12}{'Run 1':>9}{'Run 2':>9}{'Run 3':>9}{'Mean':>9}")
for mode, times in rows.items():
    print(f"{mode:<12}" + "".join(f"{t:>9.3f}" for t in times) + f"{statistics.mean(times):>9.3f}")
