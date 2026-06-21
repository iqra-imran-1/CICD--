# Assignment 11 — CI/CD Fundamentals with FastAPI

This repository contains a completed FastAPI Task Manager API assignment with tests, linting, formatting checks, a GitHub Actions CI workflow, and a simulated deployment job.

## Project files

- `main.py` — FastAPI starter application
- `requirements.txt` — runtime and test dependencies
- `test_main.py` — five passing pytest tests
- `.github/workflows/ci.yml` — CI/CD workflow with `test` and `deploy` jobs
- `REFLECTION.md` — required assignment reflection

## Run locally

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install black flake8
uvicorn main:app --reload
```

FastAPI docs will be available at `/docs` while the server is running.

## Run checks locally

```bash
black --check .
flake8 .
pytest -v
```

## GitHub Actions screenshot note

The assignment asks for screenshots of one failed and one passing Actions run. Those screenshots must be captured after this folder is pushed to your own GitHub repository, because a real Actions run cannot be generated from this offline file package.
