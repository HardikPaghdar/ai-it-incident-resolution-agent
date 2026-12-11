# IT Incident Resolution Agent

A synthetic incident triage demo with severity classification, target SLA minutes, runbook retrieval and human review.

[![CI](https://github.com/HardikPaghdar/ai-it-incident-resolution-agent/actions/workflows/ci.yml/badge.svg)](https://github.com/HardikPaghdar/ai-it-incident-resolution-agent/actions)

![Architecture](docs/architecture.svg)

## Quick start

```bash
git clone https://github.com/HardikPaghdar/ai-it-incident-resolution-agent.git
cd ai-it-incident-resolution-agent
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m pytest -q
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Open http://127.0.0.1:8000 for the interactive dashboard or /docs for Swagger. Offline lexical retrieval requires no key. Optionally export GEMINI_API_KEY and GEMINI_MODEL before starting and enable the Gemini checkbox. Questions and matching synthetic records are sent to Google when enabled. Do not enter confidential data. Provider errors fall back to offline retrieval.

## API

- GET /api/records — severity and SLA target assessments
- POST /api/ask — question and optional use_llm boolean
- POST /api/records/{record_id}/review — approved boolean and reviewer string; records decision only
- GET /api/reviews — in-memory review history
- GET /health — health check

Import postman/collection.json for examples.

## Docker

```bash
docker build -t incident-demo .
docker run --rm -p 127.0.0.1:8000:8000 incident-demo
```

## Scope

Alert counts are pre-grouped fixtures, not actual correlation. No live monitoring, SLA clock, Slack/GitHub integration, root cause verification, authentication, persistence or command execution. Retrieval uses lexical overlap, not embeddings. Reviews reset on restart. Gemini output is unverified decision support. Docker build, browser rendering and live provider calls are not independently tested. CI covers offline API behavior and HTTP serving. See [business case](docs/case-study.md).
