from scripts.generate_synthetic_events import build_rows
from autonomous_noc_rca.rca import analyze_events, classify_event


def test_classifies_bgp_instability():
    row = build_rows(count=1).iloc[0].copy()
    row["service"] = "Core routing"
    row["signal"] = "bgp_flap"

    result = classify_event(row)

    assert result.category == "BGP route instability"
    assert result.confidence > 0.8


def test_analyze_events_adds_priority_and_recommendation():
    analyzed = analyze_events(build_rows(count=10))

    assert {"root_cause", "priority", "recommended_action"}.issubset(analyzed.columns)
    assert set(analyzed["priority"]).issubset({"High", "Medium", "Low"})
