# Architecture

The lab follows a simple NOC triage path.

1. Load synthetic event rows.
2. Classify likely root cause from event signals.
3. Score severity from impact, duration, and affected devices.
4. Attach remediation recommendations.
5. Produce a Markdown report for review.

## Design Boundaries

This is not a production AIOps platform. It does not consume live telemetry, open tickets, or execute remediation. The goal is to show an explainable analysis workflow that could later sit behind approved monitoring APIs or ticket exports.
