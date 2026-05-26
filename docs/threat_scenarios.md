# Threat Scenarios (Starter Matrix)

This file documents starter scenarios for portfolio demonstrations.

## Scenario 1: Recon Sweep

- Goal: Validate external visibility and exposed surface
- Task type: `recon`
- Typical payload keys: `target`, `technique`, `wordlist`
- ATT&CK relation: T1595 Active Scanning
- Blue Team expected output: detection logs, triage notes, blocked indicators

## Scenario 2: Suspicious Access Simulation (Planned)

- Goal: Test alert quality for authentication anomalies
- Task type: `initial-access-sim`
- ATT&CK relation: T1078 Valid Accounts (simulation context)
- Blue Team expected output: account monitoring, containment workflow

## Scenario 3: Lateral Movement Drill (Planned)

- Goal: Exercise response runbooks and segmentation controls
- Task type: `lateral-movement-sim`
- ATT&CK relation: T1021 Remote Services
- Blue Team expected output: network pivot detection and isolation decision

## Notes

This project does not execute real offensive actions by default.
It models and logs simulation flows for training and control validation.
