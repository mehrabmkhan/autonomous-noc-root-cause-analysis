from pathlib import Path

import pandas as pd


REQUIRED_COLUMNS = {
    "event_id",
    "site",
    "service",
    "signal",
    "metric_value",
    "duration_minutes",
    "affected_devices",
    "customer_impact",
}


def load_events(path: str | Path) -> pd.DataFrame:
    frame = pd.read_csv(path)
    missing = REQUIRED_COLUMNS.difference(frame.columns)
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(sorted(missing))}")
    return frame
