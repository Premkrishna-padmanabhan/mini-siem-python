from datetime import datetime


def read_logs(file_path):
    parsed_logs = []

    with open(file_path, "r") as file:
        for line in file:
            parts = line.strip().split(" ")

            timestamp = datetime.strptime(
                parts[0] + " " + parts[1],
                "%Y-%m-%d %H:%M:%S"
            )

            event_type = parts[2]
            user = parts[3].split("=")[1]
            ip = parts[4].split("=")[1]

            parsed_logs.append({
                "timestamp": timestamp,
                "event": event_type,
                "user": user,
                "ip": ip
            })

    return parsed_logs