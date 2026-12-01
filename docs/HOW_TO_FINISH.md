# How to finish the lab (about 60-75 minutes)

The code, tests, CI workflow, diagrams, README, Postman collection and the Word report are done.
What is left needs YOUR accounts: Trello, GitHub, Postman. Do the steps in this order.

Unzip `student-management-system.zip` first. All commands below run inside that folder.

---
## Step 1. Check the app runs (5 min)
```
python -m venv .venv
.venv\Scripts\activate          (Mac/Linux: source .venv/bin/activate)
pip install -r requirements.txt
python -m unittest discover -s tests -v      -> must say OK (24 tests)
python run.py                                -> open http://127.0.0.1:5000/
```
Leave the server running for Step 3.

## Step 2. Trello (10 min) -> report Task 1(a)
1. trello.com -> Create board "Student Management System". Lists: To Do, In Progress, Done.
2. Add 5 cards: Design, API, Testing, CI, Performance measurement.
3. On each card: add yourself as Member and set a Due date (same names as the table in the report).
4. Screenshot 1: all cards in To Do. Move 2 cards to In Progress / Done -> Screenshot 2. Move all to Done -> Screenshot 3.
5. Copy the board link (Share) for the cover table.

## Step 3. Postman (15 min) -> report Task 3(b) and Task 5(b)
1. Postman -> Import -> `postman/student_management.postman_collection.json`.
2. Send requests 1 to 6 in order. Screenshot each (method, URL, status and body must be visible):
   POST (201), GET (200), PUT (200), DELETE (200), and one error (request 5 = 400 or 6 = 404).
3. Requests 7, 8, 9 = `/process` for sequential, threaded, asyncio. Send EACH one 3 times and write down `elapsed_seconds`.
   Take one screenshot per mode.
4. Compare with the table in the report (sequential about 8.0 s, threaded and asyncio about 2.0 s).
   If your three numbers differ, type your numbers into the report table and update the Mean (average of 3).
   Optional check: `python scripts/run_experiment.py` prints the same table.

## Step 4. Git (20 min) -> report Task 2(b)
Run these in order (tested). Replace the email with yours.
```
git init -b main
git config user.name "Imsaal Sikandar"
git config user.email "you@example.com"

# 1) baseline commit (only the original code)
git add baseline/app_v1.py README.md .gitignore requirements.txt
git commit -m "Baseline: initial single-file student API"

# 2) feature branch with the refactoring
git switch -c feature/refactor
```
Open README.md and change the line `**Status:** work in progress` to `**Status:** refactored version with tests and CI`, save, then:
```
git add .
git commit -m "Refactor: layers, constants, type hints, tests, UI, CI workflow"

# 3) go back to main and change the SAME line differently
git switch main
```
Open README.md, change the same Status line to `**Status:** baseline version only`, save, then:
```
git commit -am "Update status line on main"

# 4) merge -> you get a conflict on purpose
git merge feature/refactor
```
You will see `CONFLICT (content): Merge conflict in README.md`. **Screenshot this.**
Open README.md: you see `<<<<<<< HEAD`, `=======`, `>>>>>>> feature/refactor`. **Screenshot the file with the markers.**
Keep ONE Status line (for example `**Status:** refactored version with tests and CI`) and delete all three marker lines. Save, then:
```
git add README.md
git commit -m "Merge feature/refactor and resolve README conflict"
git log --oneline --graph --all          <- screenshot this
```

## Step 5. GitHub + CI (20 min) -> report Task 2(b) and Task 4(b)
1. github.com -> New repository -> name `student-management-system`, Public, do NOT add README/.gitignore. Create.
2. Push (paste your repo URL):
```
git remote add origin https://github.com/YOUR-USERNAME/student-management-system.git
git push -u origin main
git push origin feature/refactor
```
   (If asked to log in, use the browser sign-in. If it asks for a password, create a Personal Access Token in GitHub Settings -> Developer settings and paste it as the password.)
3. Open the repo -> **Actions** tab. The first run should be GREEN. Screenshot the repo page too.
4. **Failing run:** open `app/constants.py`, change `(90, "A")` to `(95, "A")`, then
```
git commit -am "Temporary change to break the grade tests"
git push
```
   Actions tab -> the new run turns RED. Open it, screenshot the red run and the failing test in the log. Copy its URL.
5. **Passing run:** change it back to `(90, "A")`, then
```
git commit -am "Fix grade threshold"
git push
```
   Actions tab -> GREEN. Screenshot and copy its URL.

## Step 6. Fill the report (10 min)
Open `SCAD_Lab_Report.docx`. Every yellow item is yours to replace:
- Cover table: roll number, GitHub link, Trello link.
- Yellow dashed boxes = delete the box and paste your screenshot (Insert -> Picture).
- Yellow links in Task 4(b) = paste the failing / passing run URLs.
- Use Ctrl+F and search `INSERT`, `PASTE`, `ENTER` to be sure none are left.

Optional (the lab says draw.io): open app.diagrams.net -> Arrange -> Insert -> Advanced -> Mermaid -> paste the text from `docs/diagrams/*.mmd` -> Insert -> File -> Export as PNG, and swap the 3 diagram pictures.

## Final check before submitting
- [ ] Roll number, repo link and Trello link filled in
- [ ] 3 Trello screenshots, 4 Git screenshots, 5 Postman + 3 process screenshots, 2 CI screenshots
- [ ] Repo contains app/, tests/, .github/workflows/ci.yml and README.md
- [ ] Report timing table matches your Postman numbers
