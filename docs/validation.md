# Validation

Run these commands from the repository root:

```bash
python -m pip install -e . -r requirements.txt
python -m compileall src tests scripts
python scripts/generate_synthetic_events.py
python scripts/validate_sample_data.py
pytest -q
python -m autonomous_noc_rca.cli analyze --data data/synthetic_noc_events.csv --output reports/rca_summary.md
```

The report should include likely root causes, priority, impacted services, and recommended next actions.
