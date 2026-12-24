# Run karne ka tareeqa (Windows, VS Code terminal)

## 1. Setup
Zip extract karein, `campus_events` folder VS Code mein kholein.
    python -m venv venv
    venv\Scripts\activate
    pip install -r requirements.txt
(activate block ho to: Set-ExecutionPolicy -Scope Process RemoteSigned)

## 2. App chalayein
    $env:ADMIN_PIN="4321"
    python main.py
Option 4 (PIN type karte waqt nazar nahi aata): title `AI Seminar`, capacity `2`.
Phir 1, phir 2 (ID 1, Ali), dobara 2 (ID 1, ali) -> duplicate error.  SS: Figure 2.

## 3. Git (har step ke baad code parh lein)
    git init
    git add .gitignore events
    git commit -m "Add event model, validation, storage and service"
    git add main.py README.md HOW_TO_RUN.md
    git commit -m "Add command-line interface and notes"
    git add tests pytest.ini requirements.txt
    git commit -m "Add automated tests"
    git log --oneline          (SS: Figure 3)

## 4. Defect
events/service.py mein `>= event.capacity` ko `> event.capacity` karein, save.
    pytest tests -k capacity_limit -v      (SS: Figure 4, FAIL)
Wapas `>=` karein, save, same command   (SS: Figure 5, PASS)
AI se poochein (SS: Figure 6):
"test_capacity_limit fails with DID NOT RAISE. Here is register(): [code]. Why?"

## 5. Coverage
    pytest -v --cov=events --cov-report=term-missing     (SS: Figure 7)

## 6. GitHub Actions
GitHub par nayi PRIVATE repo banayein (README ke baghair).
    git add .github
    git commit -m "Add CI workflow"
    git branch -M main
    git remote add origin https://github.com/Muniba-ishfaq33/campus-events.git
    git push -u origin main
Actions tab: green run.
Ab defect dobara daalein:
    git commit -am "Demo: inject capacity defect"
    git push                 (red run, SS: Figure 8)
`>=` wapas karein:
    git commit -am "Fix capacity check"
    git push                 (green run, SS: Figure 9)

## Screenshots
1 AI se requirements wali chat | 2 running app | 3 git log | 4 test FAIL |
5 test PASS | 6 AI diagnosis | 7 tests + coverage | 8 Actions red | 9 Actions green
Har SS mein command aur output dono nazar aayein.
