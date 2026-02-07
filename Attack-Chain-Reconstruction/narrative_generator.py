def generate_narrative(chain):
    narrative = []
    narrative.append("Incident Summary:\n")

    for step in chain:
        phase = step["phase"]
        details = step["details"]

        if phase == "Initial Access / Execution":
            narrative.append(
                "The attack likely began with execution of PowerShell, indicating possible phishing or script-based entry."
            )

        elif phase == "Persistence":
            narrative.append(
                "The attacker attempted persistence by modifying registry keys to maintain access after reboot."
            )

        elif phase == "Command and Control":
            narrative.append(
                "Outbound network connections suggest command-and-control communication with an external server."
            )

        elif phase == "Payload Delivery / Impact":
            narrative.append(
                "Files were created on disk, possibly indicating payload execution or data staging."
            )

    return "\n".join(dict.fromkeys(narrative))
