
from datetime import datetime
import pandas as pd


def generate_report(data, alerts):

    total_events = len(data)

    failed_logins = (
        data["Event"].astype(str).str.strip().str.lower()
        == "failed login"
    ).sum()

    total_alerts = len(alerts)

    report = []

    report.append("CYBERGUARD AI")
    report.append("SECURITY ANALYSIS REPORT")
    report.append("=" * 45)

    report.append(
        f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    )

    report.append("")
    report.append("1. SECURITY SUMMARY")
    report.append("-" * 30)

    report.append(f"Total Events: {total_events}")
    report.append(f"Failed Logins: {failed_logins}")
    report.append(f"Detected Alerts: {total_alerts}")

    report.append("")
    report.append("2. DETECTED THREATS")
    report.append("-" * 30)

    if alerts.empty:

        report.append("No matching suspicious patterns detected.")

    else:

        for index, alert in alerts.iterrows():

            report.append(f"Alert {index + 1}")

            report.append(
                f"Username: {alert.get('Username', 'Unknown')}"
            )

            report.append(
                f"Source IP: {alert.get('Source IP', 'Unknown')}"
            )

            report.append(
                f"Severity: {alert.get('Severity', 'Unknown')}"
            )

            report.append(
                f"Description: {alert.get('Alert', 'Unknown')}"
            )

            report.append("")

    report.append("")
    report.append("3. SECURITY RECOMMENDATIONS")
    report.append("-" * 30)

    report.append("Review suspicious authentication activity.")
    report.append("Verify affected user accounts.")
    report.append("Review related security logs.")
    report.append("Follow incident response procedures.")

    report.append("")
    report.append("END OF REPORT")

    return "\n".join(report)
