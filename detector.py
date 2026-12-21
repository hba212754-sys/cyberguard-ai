
import pandas as pd


def detect_threats(data):

    alerts = []

    required = ["Username", "Source IP", "Event"]

    if not all(col in data.columns for col in required):
        raise ValueError(
            "CSV must contain Username, Source IP and Event columns."
        )

    # Standardise event values
    events = data["Event"].astype(str).str.strip().str.lower()

    failed = data[events == "failed login"].copy()

    # 1. Brute-force detection
    counts = failed.groupby(
        ["Username", "Source IP"]
    ).size()

    for (username, ip), count in counts.items():

        if count >= 5:
            severity = "High"
            description = "Possible brute-force activity"

        elif count >= 3:
            severity = "Medium"
            description = "Multiple failed login attempts"

        else:
            continue

        alerts.append({
            "Username": username,
            "Source IP": ip,
            "Failed Attempts": int(count),
            "Severity": severity,
            "Alert": description
        })

    # 2. Multiple account attack detection
    ip_accounts = failed.groupby("Source IP")["Username"].nunique()

    for ip, account_count in ip_accounts.items():

        if account_count >= 3:

            alerts.append({
                "Username": "Multiple accounts",
                "Source IP": ip,
                "Failed Attempts": int(
                    len(failed[failed["Source IP"] == ip])
                ),
                "Severity": "High",
                "Alert": "One IP attempted access to multiple accounts"
            })

    return pd.DataFrame(
        alerts,
        columns=[
            "Username",
            "Source IP",
            "Failed Attempts",
            "Severity",
            "Alert"
        ]
    )

