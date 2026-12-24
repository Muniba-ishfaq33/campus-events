# Campus Event Registration (CSE325 Lab Final)

Run: `python main.py`  (admin needs the `ADMIN_PIN` environment variable)
Test: `pytest -v --cov=events --cov-report=term-missing`

Design: the Repository pattern keeps storage separate from business rules.
Limitation: students are identified by name only, and data.json is meant for one user at a time.
