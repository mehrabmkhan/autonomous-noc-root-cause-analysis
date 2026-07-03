from argparse import ArgumentParser

from .data import load_events
from .rca import analyze_events
from .report import build_report, write_report


def build_parser() -> ArgumentParser:
    parser = ArgumentParser(description="Analyze synthetic NOC events for likely root cause")
    subparsers = parser.add_subparsers(dest="command", required=True)

    analyze = subparsers.add_parser("analyze")
    analyze.add_argument("--data", required=True)
    analyze.add_argument("--output", required=True)
    return parser


def main() -> int:
    args = build_parser().parse_args()
    events = load_events(args.data)
    analyzed = analyze_events(events)
    report = build_report(analyzed)
    write_report(args.output, report)
    print(f"Wrote RCA report to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
