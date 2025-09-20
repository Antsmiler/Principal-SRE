# LogSentinel

A Python log monitoring toolkit with CLI and web UI.

## Features
- Watchers for directories/files
- Live tail with filters, search, highlight, pause/resume
- Rule engine (YAML)
- Anomaly detection (Z-score)
- Alerts: Slack, Email, Teams
- SQLite/PostgreSQL persistence
- FastAPI backend, Jinja2/HTMX frontend
- Dockerized, systemd unit

## Quickstart
```bash
pip install .
logsentinel --help
```

## Architecture
![diagram](docs/architecture.png)

See `ALERTS.md`, `RULES.md` for more.