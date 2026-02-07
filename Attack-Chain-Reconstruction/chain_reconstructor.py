from attack_mapper import map_attack_phase

def reconstruct_chain(timeline):
    chain = []

    for event in timeline:
        phase = map_attack_phase(event)
        if phase:
            chain.append({
                "time": event["time"],
                "phase": phase,
                "details": event["data"]
            })

    return chain
