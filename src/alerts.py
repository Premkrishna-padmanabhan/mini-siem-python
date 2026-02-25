import json

def save_alerts(alerts, filename="../alerts.json"):
    with open(filename, "w") as f:
        json.dump(alerts, f, indent=4, default=str)