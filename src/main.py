from parser import read_logs
from detection import detect_bruteforce, detect_admin_login
from mitre_mapping import map_to_mitre
from alerts import save_alerts

def main():
    logs = read_logs("../logs/sample_logs.txt")

    alerts = []
    alerts.extend(detect_bruteforce(logs))
    alerts.extend(detect_admin_login(logs))

    mapped_alerts = [map_to_mitre(alert) for alert in alerts]

    save_alerts(mapped_alerts)

    print("Alerts Generated:")
    for alert in mapped_alerts:
        print(alert)

if __name__ == "__main__":
    main()