# RedSim v2

[![CI](https://github.com/vianakaique12/redsim/actions/workflows/ci.yml/badge.svg)](https://github.com/vianakaique12/redsim/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/python-3.12%20%7C%203.13-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.111%2B-009688)](https://fastapi.tiangolo.com/)

**RedSim v2** is a Purple Team simulation API built with FastAPI. It simulates MITRE ATT&CK-mapped security tasks, enforces authentication and rate limiting, and emits structured JSON logs for SIEM ingestion.

> Built as a portfolio project by a cybersecurity-focused ADS student for hands-on Purple Team and security automation practice.

---

## Why this project

This project demonstrates practical skills for junior security engineering roles:

- Python backend engineering for security automation
- API hardening controls (auth, throttling, request traceability)
- MITRE ATT&CK technique mapping per simulation task
- Threat simulation workflow foundation
- CI and automated tests for engineering discipline

---

## Core features

| Feature | Description |
|---|---|
| Task simulation | `POST /simulate/task` with ATT&CK technique mapping |
| Auth | Bearer token via environment variable |
| Rate limiting | Per-IP throttling via `slowapi` |
| Correlation ID | `X-Request-ID` header on every response |
| Structured logging | JSON logs with UTC timestamps (SIEM-ready) |
| Crypto abstraction | AES-GCM provider for secure data workflows |
| Docker | Single-command container execution |
| CI | GitHub Actions on Python 3.12 and 3.13 |

---

## Architecture

```text
Client
  │
  ▼
API Layer        (api/routes.py · api/dependencies.py · api/middleware.py)
  │
  ▼
Service Layer    (services/simulation_service.py)
  │
  ▼
Domain Layer     (domain/models.py · domain/crypto_interface.py)
  │
  ▼
Infrastructure   (infrastructure/config.py · infrastructure/logging.py · infrastructure/crypto.py)
  │
  ▼
Agent Layer      (agent/simulator.py)
```

---

## Endpoints

| Method | Path | Auth | Description |
|---|---|---|---|
| `GET` | `/` | No | Project metadata |
| `GET` | `/health` | No | Health check |
| `POST` | `/simulate/task` | Bearer token | Simulate a Purple Team task |

---

## Quick start

```bash
# Clone and enter the project
git clone https://github.com/vianakaique12/redsim.git
cd redsim

# Create virtual environment
python -m venv .venv

# Activate (Linux/Mac)
source .venv/bin/activate
# Activate (Windows PowerShell)
.venv\Scripts\Activate.ps1

# Install dependencies and configure
pip install -r requirements.txt
cp .env.example .env   # Windows: Copy-Item .env.example .env

# Edit .env and set a token >= 32 chars
# API_TOKEN=your_secure_token_here

# Run
uvicorn main:app --reload
```

Open `http://127.0.0.1:8000/docs` to access the interactive Swagger UI.

---

## Simulate a task

```bash
# Recon sweep
curl -X POST "http://127.0.0.1:8000/simulate/task" \
  -H "Authorization: Bearer <API_TOKEN>" \
  -H "Content-Type: application/json" \
  -d @examples/task_recon.json

# Initial access simulation
curl -X POST "http://127.0.0.1:8000/simulate/task" \
  -H "Authorization: Bearer <API_TOKEN>" \
  -H "Content-Type: application/json" \
  -d @examples/task_initial_access.json
```

Example response:

```json
{
  "status": "simulated",
  "task_type": "recon",
  "technique_id": "T1595",
  "technique_name": "Active Scanning",
  "processed_at": "2026-05-25T14:00:00.000000+00:00"
}
```

---

## Supported task types

| Task type | ATT&CK ID | Technique |
|---|---|---|
| `recon` | T1595 | Active Scanning |
| `initial-access-sim` | T1078 | Valid Accounts |
| `lateral-movement-sim` | T1021 | Remote Services |
| `resource-development` | T1583 | Acquire Infrastructure |
| `phishing-sim` | T1566 | Phishing |

---

## Tests and quality

```bash
pip install -r requirements-dev.txt

# Run tests
pytest -q

# Lint
ruff check .
```

---

## Docker

```bash
docker compose up --build
```

---

## CI

GitHub Actions (`.github/workflows/ci.yml`) runs tests and linting on Python 3.12 and 3.13 for every push and pull request.

---

## Security controls

| Control | Implementation |
|---|---|
| Authentication | Bearer token, minimum 32 chars, env-configured |
| Input validation | Pydantic models with strict type enforcement |
| Rate limiting | Per-IP throttling via `slowapi` |
| Correlation IDs | `X-Request-ID` on all responses for traceability |
| Structured logging | JSON + UTC timestamps for SIEM ingestion |
| Crypto provider | AES-GCM abstraction for sensitive payload handling |

See [SECURITY.md](SECURITY.md) for the vulnerability disclosure policy.

---

## Roadmap

- [ ] Scenario engine with chainable ATT&CK technique sequences
- [ ] Persist simulation events in PostgreSQL
- [ ] SIEM connectors and webhook integrations
- [ ] RBAC and scoped API keys
- [ ] Prometheus metrics and Grafana dashboards

---

## License

[MIT](LICENSE)
