from datetime import timedelta

def detect_bruteforce(logs):
    alerts = []

    logs_sorted = sorted(logs, key=lambda x: x["timestamp"])

    for i in range(len(logs_sorted)):
        if logs_sorted[i]["event"] == "LOGIN_FAILED":
            count = 1
            base_time = logs_sorted[i]["timestamp"]
            ip = logs_sorted[i]["ip"]

            for j in range(i+1, len(logs_sorted)):
                if logs_sorted[j]["ip"] == ip and logs_sorted[j]["event"] == "LOGIN_FAILED":
                    if logs_sorted[j]["timestamp"] - base_time <= timedelta(minutes=2):
                        count += 1

            if count >= 5:
                alerts.append({
                    "type": "Brute Force",
                    "ip": ip,
                    "severity": "HIGH"
                })
                break

    return alerts


def detect_admin_login(logs):
    alerts = []

    for log in logs:
        if log["event"] == "ADMIN_LOGIN":
            alerts.append({
                "type": "Admin Login",
                "ip": log["ip"],
                "severity": "MEDIUM"
            })

    return alerts