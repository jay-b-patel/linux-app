# linux-app

A Python Flask web application.

## Setup

```bash
pip install -r requirements.txt
```

No `.env` file is needed for development.

## Dev server

```bash
flask --app app run --port <port>
```

Or:

```bash
python -m flask --app app run --port <port>
```

## Validation

```bash
pip install -r requirements.txt --quiet
python -m py_compile app.py
```

These match `factory/checks.sh`.

## Project structure

- `app.py` — Flask application with routes
- `requirements.txt` — Python dependencies

## Software factory

`/factory run` builds every open GitHub issue labeled `factory` through
intake → spec → build → gate → review → approve, one PR per issue. State is in
`factory/jobs/` (gitignored); `factory/bin/job` is its only writer. Checks:
`factory/checks.sh`. Dashboard: `cd factory && python3 -m http.server`, then
open http://localhost:8000/dashboard.html.

Each job works in its own git worktree, a full checkout of the repo at
`.worktrees/<job-id>` (gitignored). A tool run from the repo root that doesn't
read `.gitignore` sees those copies too; exclude `.worktrees/` in its config.
