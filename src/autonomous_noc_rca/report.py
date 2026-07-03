from pathlib import Path

import pandas as pd


def build_report(analyzed: pd.DataFrame) -> str:
    counts = analyzed["priority"].value_counts().reindex(["High", "Medium", "Low"], fill_value=0)
    root_causes = analyzed["root_cause"].value_counts()

    lines = [
        "# Autonomous NOC RCA summary",
        "",
        "This report is based on synthetic NOC event data only.",
        "",
        f"- Total events reviewed: {len(analyzed)}",
        f"- High priority incidents: {int(counts['High'])}",
        f"- Medium priority incidents: {int(counts['Medium'])}",
        f"- Low priority incidents: {int(counts['Low'])}",
        "",
        "## Root cause distribution",
        "",
    ]

    for cause, count in root_causes.items():
        lines.append(f"- {cause}: {count}")

    lines.extend(["", "## Top incidents", ""])
    for _, row in analyzed.head(8).iterrows():
        lines.append(
            f"- {row['event_id']} | {row['site']} | {row['priority']} | {row['root_cause']} "
            f"| confidence={row['confidence']:.2f} | {row['recommended_action']}"
        )

    lines.extend(
        [
            "",
            "## Operator notes",
            "",
            "- Treat this as a triage accelerator, not an automated remediation system.",
            "- Human review is required before making network changes.",
            "- Real integrations should use approved monitoring APIs or exported tickets.",
        ]
    )
    return "\n".join(lines)


def write_report(path: str | Path, text: str) -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(text, encoding="utf-8")
