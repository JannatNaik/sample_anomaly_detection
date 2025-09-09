def check_rules(ping):
    # Example rule: battery too low
    if ping["battery"] < 10:
        return {
            "tourist_id": ping["id"],
            "type": "LOW_BATTERY",
            "confidence": 0.95,
            "location": (ping["lat"], ping["lon"])
        }
    return None
