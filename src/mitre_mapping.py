def map_to_mitre(alert):
    mitre_map = {
        "Brute Force": "T1110",
        "Admin Login": "T1078"
    }

    alert["mitre_technique"] = mitre_map.get(alert["type"], "Unknown")
    return alert