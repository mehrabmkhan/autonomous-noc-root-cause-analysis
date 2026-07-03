# Autonomous NOC RCA summary

This report is based on synthetic NOC event data only.

- Total events reviewed: 60
- High priority incidents: 31
- Medium priority incidents: 27
- Low priority incidents: 2

## Root cause distribution

- Physical or interface errors: 12
- Device resource pressure: 12
- BGP route instability: 11
- WAN degradation: 9
- Access network incident: 9
- DNS service impact: 7

## Top incidents

- EVT-0012 | Scarborough-Branch | High | BGP route instability | confidence=0.88 | Check BGP session state, route policy changes, and upstream reachability.
- EVT-0004 | Ottawa-Edge | High | BGP route instability | confidence=0.88 | Check BGP session state, route policy changes, and upstream reachability.
- EVT-0058 | Scarborough-Branch | High | BGP route instability | confidence=0.88 | Check BGP session state, route policy changes, and upstream reachability.
- EVT-0030 | Scarborough-Branch | High | BGP route instability | confidence=0.88 | Check BGP session state, route policy changes, and upstream reachability.
- EVT-0015 | Scarborough-Branch | High | BGP route instability | confidence=0.88 | Check BGP session state, route policy changes, and upstream reachability.
- EVT-0043 | Ottawa-Edge | High | WAN degradation | confidence=0.84 | Validate circuit health, provider alerts, interface counters, and failover path.
- EVT-0026 | Ottawa-Edge | High | WAN degradation | confidence=0.84 | Validate circuit health, provider alerts, interface counters, and failover path.
- EVT-0009 | Ottawa-Edge | High | WAN degradation | confidence=0.84 | Validate circuit health, provider alerts, interface counters, and failover path.

## Operator notes

- Treat this as a triage accelerator, not an automated remediation system.
- Human review is required before making network changes.
- Real integrations should use approved monitoring APIs or exported tickets.