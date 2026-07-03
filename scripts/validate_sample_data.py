from autonomous_noc_rca.data import REQUIRED_COLUMNS, load_events


def main() -> int:
    frame = load_events("data/synthetic_noc_events.csv")
    if frame.empty:
        raise SystemExit("sample data is empty")
    if set(frame["customer_impact"]).difference({"low", "medium", "high"}):
        raise SystemExit("customer_impact contains unexpected values")
    if not REQUIRED_COLUMNS.issubset(frame.columns):
        raise SystemExit("sample data is missing required columns")
    print(f"Loaded {len(frame)} synthetic NOC events from data/synthetic_noc_events.csv")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
