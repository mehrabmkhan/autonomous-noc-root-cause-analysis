from scripts.generate_synthetic_events import build_rows
from autonomous_noc_rca.data import REQUIRED_COLUMNS


def test_synthetic_events_have_required_columns():
    frame = build_rows(count=12)

    assert REQUIRED_COLUMNS.issubset(frame.columns)
    assert len(frame) == 12
