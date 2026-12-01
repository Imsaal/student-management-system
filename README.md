# Student Management System (SCAD Lab – CCA)

A small Flask web application to manage student records (name + mark 0–100),
with a JSON API, grade calculation, unit tests, a GitHub Actions CI workflow
and a concurrency experiment (sequential vs threaded vs asyncio).

**Author:** Imsaal Sikandar – Air University, Kamra  
**Course:** Software Construction and Development Lab (Instructor: Mr. Danish Munir)  
**Status:** refactored version with tests and CI  

## Project layout
```
app/            Flask package (routes, services, repository, grading, processing, UI)
baseline/       app_v1.py – the original un-refactored code (used in Task 2)
tests/          unittest suites (grading, API, processing)
scripts/        run_experiment.py – 3 timed runs per processing mode
postman/        Postman collection (import into Postman)
.github/workflows/ci.yml   CI: runs the unit tests on every push
```

## Local setup
```bash
git clone <your-repo-url>
cd <repo-folder>
python -m venv .venv
# Windows:  .venv\Scripts\activate        macOS/Linux:  source .venv/bin/activate
pip install -r requirements.txt
```

## Run the app
```bash
python run.py
```
Open <http://127.0.0.1:5000/> in the browser.

## API
| Method | URL | Success | Errors |
|---|---|---|---|
| GET | `/students` | 200 list | – |
| POST | `/students` body `{"name": "Ali", "mark": 85}` | 201 record | 400 invalid input |
| PUT | `/students/<id>` same body | 200 record | 400 invalid, 404 missing |
| DELETE | `/students/<id>` | 200 message | 404 missing |
| GET | `/process?mode=sequential\|threaded\|asyncio` | 200 timing + results | 400 bad mode |

Grade scale: A ≥ 90, B ≥ 80, C ≥ 70, D ≥ 60, F < 60.

## Run the tests
```bash
python -m unittest discover -s tests -v
```

## Run the timing experiment
With the server running, in a second terminal:
```bash
python scripts/run_experiment.py
```
