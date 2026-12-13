# ResearchDesk

ResearchDesk is a learning project for a document-grounded research assistant
that helps human reviewers find information in life insurance policy wordings,
riders, underwriting guidelines, and claims procedures. It supports human
review; it does not make coverage, underwriting, or claims decisions.

Use synthetic or public sample data only. Do not add real customer, policy,
claim, or employer information to this repository.

## Project status

This repository currently contains the initial project skeleton, settings,
structured logging, and tests. Ingestion, storage, API, retrieval, and agent
features will be added in later milestones.

## Setup

Requires Python 3.14 or newer.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
Copy-Item .env.example .env
pytest
```

Settings are read from the process environment. Copy `.env.example` to `.env`
as a reference and set environment variables in your shell or development
environment; the application does not automatically parse `.env` files.
Structured logs are emitted as JSON lines to standard error.

## Layout

- `src/researchdesk/` — application package
- `tests/` — automated tests
- `data/samples/` — synthetic or public sample data only
- `evals/` — evaluation cases
- `docs/` — project documentation


Day 1- test

Set-Location 'D:\code\ReaserachDesk'
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
python -m pytest



python -c "import logging; from researchdesk.logging_config import configure_logging; configure_logging(); logging.getLogger('researchdesk').info('ResearchDesk startup')"