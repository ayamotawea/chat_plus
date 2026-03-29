# CPV AI Agent

CPV AI Agent is a Python/FastAPI service scaffold for an AI agent backend. This repository currently contains the project structure, importable package boundaries, and local developer setup only. Business logic, CI, and test implementations are intentionally deferred.

## Requirements

- Python 3.11 or newer
- `pip`

## Setup

1. Clone the repository and move into the project directory.
2. Create a virtual environment.

```powershell
python -m venv .venv
```

3. Activate the virtual environment.

```powershell
.\.venv\Scripts\Activate.ps1
```

4. Upgrade `pip` and install the initial dependencies.

```powershell
python -m pip install --upgrade pip
pip install fastapi "uvicorn[standard]" pytest
```

## Run The App

Start the FastAPI development server with:

```powershell
uvicorn app.main:app --reload
```

Once started, the service is available at `http://127.0.0.1:8000` and the OpenAPI docs are at `http://127.0.0.1:8000/docs`.

## Run Tests

Run the full test suite:

```powershell
pytest
```

Run a single test layer:

```powershell
pytest tests/unit
```

At this stage the test folders are present, but test files have not been added yet.

## Folder Structure

```text
app/                  FastAPI application package
app/api/              HTTP routes and API wiring
app/agent/            Agent domain packages
app/integrations/     External service adapters
app/logging/          Logging configuration and helpers
app/config/           Application settings and environment config
tests/                Test suites split by scope
prompts/              Prompt assets outside Python packages
docs/                 Project and operational documentation
```

## Notes For Collaboration

- Keep runtime code inside the `app` package to avoid ad hoc imports.
- Add new integrations and agent capabilities in their existing subpackages instead of creating parallel folder trees.
- Keep prompt assets that are not Python modules in the top-level `prompts/` directory.
