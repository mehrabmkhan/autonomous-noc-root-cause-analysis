# Autonomous NOC root cause analysis

This repository is a synthetic NOC operations lab for incident triage, root cause classification, and remediation briefing. It models a small set of network events and turns them into an operator-readable root cause report.

The project uses demo data only. It does not connect to production monitoring systems, ticketing platforms, or customer networks.

## What This Demonstrates

- synthetic network event generation for NOC scenarios
- deterministic root cause classification
- severity and blast-radius scoring
- remediation recommendations for common network incidents
- Markdown reports for incident review
- CI checks for package install, syntax, data validation, and unit tests

## Incident Types

- WAN degradation
- BGP route instability
- interface errors
- device resource pressure
- DNS service impact
- access switch outage

## Layout

- `data/` contains synthetic event data only
- `src/` contains the RCA engine, scoring logic, report builder, and CLI
- `scripts/` generates and validates sample data
- `tests/` covers classifier, scoring, and report behavior
- `reports/` contains example output
- `docs/` contains architecture, validation, and cleanup notes
- `diagrams/` contains the architecture sketch
- `screenshots/` is a placeholder only

## Local Setup

```bash
python -m venv .venv
.venv\Scripts\activate
python -m pip install -e . -r requirements.txt
```

## Generate Sample Events

```bash
python scripts/generate_synthetic_events.py
```

## Run RCA

```bash
python -m autonomous_noc_rca.cli analyze --data data/synthetic_noc_events.csv --output reports/rca_summary.md
```

## Validation

```bash
python -m compileall src tests scripts
python scripts/validate_sample_data.py
pytest -q
```

CI runs the same core checks on relevant pushes and pull requests.

## Compliance Note

This is a lab. It uses synthetic events and rule-based classification so the results are explainable. Real integrations should use approved monitoring APIs, ticket exports, or manually approved datasets.

## Cleanup

Remove generated files under `reports/` if you want a clean local workspace.
