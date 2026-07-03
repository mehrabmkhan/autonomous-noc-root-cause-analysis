from scripts.generate_synthetic_events import build_rows
from autonomous_noc_rca.rca import analyze_events
from autonomous_noc_rca.report import build_report


def test_report_contains_operator_context():
    report = build_report(analyze_events(build_rows(count=12)))

    assert "Autonomous NOC RCA summary" in report
    assert "synthetic NOC event data" in report
    assert "Human review is required" in report
