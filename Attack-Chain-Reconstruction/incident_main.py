from timeline_builder import build_timeline
from chain_reconstructor import reconstruct_chain
from narrative_generator import generate_narrative

timeline = build_timeline(150)
attack_chain = reconstruct_chain(timeline)

print("\n--- ATTACK CHAIN ---\n")
for step in attack_chain:
    print(f"{step['time']} → {step['phase']}")

report = generate_narrative(attack_chain)

print("\n--- INCIDENT REPORT ---\n")
print(report)

with open("incident_report.txt", "w") as f:
    f.write(report)
