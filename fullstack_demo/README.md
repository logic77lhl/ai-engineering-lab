# Local Full-Stack Demo

A small local application that connects browser HTML/CSS/JavaScript, a FastAPI JSON API, and SQLite. The answer engine is a deterministic local rules demo, not an LLM; no API key or network model call is involved.

## Run locally

From the repository root:

```powershell
uv sync --locked --extra web
uv run uvicorn fullstack_demo.app:app --host 127.0.0.1 --port 8000
```

Open <http://127.0.0.1:8000>. The database is created at `fullstack_demo/data/fullstack.sqlite3`. Set `HF_PRACTICE_DB_PATH` to store it elsewhere.

## Test

The tests use Python's standard-library `unittest` runner:

```powershell
uv run --locked --extra web python -m unittest fullstack_demo.tests.test_app -v
```

## Docker

Build the image and publish the service only on loopback:

```powershell
docker build -t hf-practice-fullstack .\fullstack_demo
docker run --rm -p 127.0.0.1:8000:8000 -v hf-practice-data:/app/data hf-practice-fullstack
```

This is a teaching demo without user authentication, rate limiting, production migrations, or a real model. Do not expose it directly to the public internet.

The repository's [GitHub Actions workflow](../.github/workflows/fullstack-demo.yml) runs the API/database tests and checks the browser JavaScript syntax.
