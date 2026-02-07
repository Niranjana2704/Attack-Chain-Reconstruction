# Attack-Chain-Reconstruction
Project Overview

This project implements a post-incident attack analysis engine designed from a SOC analyst and incident responder perspective.
It reconstructs attack chains from endpoint logs and generates a clear, human-readable incident narrative that explains how an attack unfolded.

Problem Statement

In real SOC environments:

• Security events are scattered across multiple logs
• Alerts lack chronological context
• Analysts manually reconstruct incidents under time pressure

This leads to:

• Delayed incident response
• Incomplete root-cause analysis
• Poor-quality incident reports

This project solves the problem by automatically reconstructing attack timelines and generating SOC-ready incident narratives.

Objectives

• Parse endpoint execution events
• Build a chronological attack timeline
• Reconstruct attacker execution chains
• Identify key attack stages
• Generate a readable incident report for SOC analysis

Key Concepts Used

Attack Chain Reconstruction
Rebuilding the sequence of attacker actions from individual, low-level security events.

Timeline Analysis
Ordering events based on timestamps to understand how the attack progressed over time.

Incident Narrative
A clear textual explanation of attacker behavior, suitable for SOC documentation and reporting.

Post-Incident Analysis
Investigation performed after detection to determine root cause, impact, and attack flow.



Tools & Technologies
• Python 3
• Endpoint execution logs
• Text-based event simulation
• SOC-style attack reconstruction logic


How the System Works

Log Parsing
chain_reconstructor.py reads raw endpoint events and extracts timestamps, processes, and execution details.

Timeline Reconstruction
Events are ordered chronologically to form a unified execution timeline.

Attack Chain Reconstruction
attack_mapper.py correlates related events and rebuilds attacker execution paths across processes.

Incident Narrative Generation
narrative_generator.py converts technical events into a clear, step-by-step explanation of the attack.

Execution Entry Point
incident_main.py orchestrates the entire process and outputs the final incident report.


Failure Scenarios & Mitigation

Incomplete Logs
Cause: Missing telemetry
Mitigation: Improve endpoint logging coverage

Incorrect Event Correlation
Cause: Unrelated events grouped together
Mitigation: Strengthen correlation rules

Unclear Timelines
Cause: Missing or inconsistent timestamps
Mitigation: Enforce strict time-based ordering

SOC Use Case

This project helps SOC analysts to:

• Quickly understand attack progression
• Reduce manual investigation effort
• Improve incident documentation quality
• Support root-cause analysis
