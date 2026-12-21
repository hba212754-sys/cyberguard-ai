
import pandas as pd


def detect_threats(data):

    alerts = []

    # Check required columns
    required = ["Username", "Source IP", "Event"]

    if not all(col in data.columns for col in required):
        raise ValueError(
            "CSV must contain Username, Source IP and Event columns."
        )

    # Count failed login attempts by user and IP
    failed = data[
        data["Event"].astype(str).str.strip().str.lower()
        == "failed login"
    ]

    counts = failed.groupby(
        ["Username", "Source IP"]
    ).size()

    for (username, ip), count in counts.items():

        if count >= 5:

            alerts.append({
                "Username": username,
                "Source IP": ip,
                "Failed Attempts": int(count),
                "Severity": "High",
                "Alert": "Repeated failed login attempts"
            })

        elif count >= 3:

            alerts.append({
                "Username": username,
                "Source IP": ip,
                "Failed Attempts": int(count),
                "Severity": "Medium",
                "Alert": "Multiple failed login attempts"
            })

    return pd.DataFrame(alerts)
