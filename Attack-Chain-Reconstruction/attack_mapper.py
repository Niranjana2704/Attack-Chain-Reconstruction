def map_attack_phase(event):
    eid = event["event_id"]
    data = event["data"]

    if eid == "1":
        image = data.get("Image", "").lower()
        if "powershell" in image:
            return "Initial Access / Execution"
        return "Execution"

    if eid == "3":
        return "Command and Control"

    if eid == "13":
        return "Persistence"

    if eid == "11":
        return "Payload Delivery / Impact"

    return None
