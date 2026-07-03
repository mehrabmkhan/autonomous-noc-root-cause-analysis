from pathlib import Path
from random import Random

import pandas as pd


SCENARIOS = [
    ("WAN", "packet_loss", 8.5, "high"),
    ("Core routing", "bgp_flap", 12.0, "high"),
    ("Access switching", "crc_errors", 220.0, "medium"),
    ("Edge firewall", "cpu_high", 91.0, "medium"),
    ("DNS", "dns_timeout", 35.0, "medium"),
    ("Campus access", "switch_unreachable", 1.0, "low"),
]


def build_rows(seed: int = 31, count: int = 60) -> pd.DataFrame:
    rng = Random(seed)
    rows: list[dict] = []
    for index in range(count):
        service, signal, base_metric, default_impact = rng.choice(SCENARIOS)
        affected = rng.randint(1, 28)
        duration = rng.randint(5, 90)
        metric = round(max(0.1, rng.gauss(base_metric, max(base_metric * 0.18, 0.5))), 2)
        impact = default_impact
        if affected >= 18 or duration >= 60:
            impact = "high"
        elif affected >= 7:
            impact = "medium"
        rows.append(
            {
                "event_id": f"EVT-{index + 1:04d}",
                "site": rng.choice(["Toronto-DC1", "Scarborough-Branch", "Mississauga-HQ", "Ottawa-Edge"]),
                "service": service,
                "signal": signal,
                "metric_value": metric,
                "duration_minutes": duration,
                "affected_devices": affected,
                "customer_impact": impact,
            }
        )
    return pd.DataFrame(rows)


def main() -> int:
    data_dir = Path("data")
    data_dir.mkdir(parents=True, exist_ok=True)
    frame = build_rows()
    path = data_dir / "synthetic_noc_events.csv"
    frame.to_csv(path, index=False)
    print(f"Wrote {len(frame)} synthetic NOC events to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
