from dataclasses import dataclass

import pandas as pd


@dataclass(frozen=True)
class RootCause:
    category: str
    confidence: float
    explanation: str
    recommended_action: str


def classify_event(row: pd.Series) -> RootCause:
    signal = str(row["signal"]).lower()
    service = str(row["service"]).lower()
    metric_value = float(row["metric_value"])

    if "bgp" in signal or "route" in signal:
        return RootCause(
            "BGP route instability",
            0.88,
            "Routing signals indicate route churn or neighbor instability.",
            "Check BGP session state, route policy changes, and upstream reachability.",
        )
    if "packet_loss" in signal or ("wan" in service and metric_value >= 5):
        return RootCause(
            "WAN degradation",
            0.84,
            "WAN service is showing sustained loss or degraded transport quality.",
            "Validate circuit health, provider alerts, interface counters, and failover path.",
        )
    if "crc" in signal or "interface_error" in signal:
        return RootCause(
            "Physical or interface errors",
            0.82,
            "Interface error counters point to a possible optic, cabling, or duplex issue.",
            "Inspect optics, cabling, port counters, and recent physical changes.",
        )
    if "cpu" in signal or "memory" in signal:
        return RootCause(
            "Device resource pressure",
            0.79,
            "Resource metrics are above normal operating range.",
            "Review process utilization, recent config changes, and control-plane load.",
        )
    if "dns" in service or "dns" in signal:
        return RootCause(
            "DNS service impact",
            0.76,
            "DNS-related signals indicate lookup failures or degraded resolver response.",
            "Check resolver health, upstream forwarding, and recent DNS changes.",
        )
    return RootCause(
        "Access network incident",
        0.68,
        "Signals indicate localized access impact without a stronger root cause match.",
        "Check access switch health, uplinks, power, and local change history.",
    )


def score_priority(row: pd.Series) -> str:
    score = 0
    score += 3 if str(row["customer_impact"]).lower() == "high" else 2 if str(row["customer_impact"]).lower() == "medium" else 1
    score += 2 if int(row["affected_devices"]) >= 15 else 1 if int(row["affected_devices"]) >= 5 else 0
    score += 2 if int(row["duration_minutes"]) >= 45 else 1 if int(row["duration_minutes"]) >= 15 else 0
    return "High" if score >= 6 else "Medium" if score >= 3 else "Low"


def analyze_events(frame: pd.DataFrame) -> pd.DataFrame:
    rows: list[dict] = []
    for _, row in frame.iterrows():
        root_cause = classify_event(row)
        rows.append(
            {
                **row.to_dict(),
                "root_cause": root_cause.category,
                "confidence": root_cause.confidence,
                "priority": score_priority(row),
                "explanation": root_cause.explanation,
                "recommended_action": root_cause.recommended_action,
            }
        )
    analyzed = pd.DataFrame(rows)
    priority_order = {"High": 3, "Medium": 2, "Low": 1}
    analyzed["priority_rank"] = analyzed["priority"].map(priority_order)
    analyzed = analyzed.sort_values(["priority_rank", "confidence", "duration_minutes"], ascending=[False, False, False])
    return analyzed.drop(columns=["priority_rank"])
