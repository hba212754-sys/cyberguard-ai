
def explain_threat(alert):

    severity = alert.get("Severity", "Unknown")
    username = alert.get("Username", "Unknown")
    ip = alert.get("Source IP", "Unknown")
    attempts = alert.get("Failed Attempts", 0)
    event = alert.get("Alert", "Suspicious activity")

    if "failed login" in event.lower():

        explanation = (
            f"Multiple failed login attempts were detected "
            f"for account {username} from IP address {ip}. "
            f"There were {attempts} failed attempts. "
            "This pattern may indicate a brute-force attempt "
            "or a user entering incorrect credentials."
        )

        investigation = [
            "Review authentication logs.",
            "Check whether the source IP is recognised.",
            "Look for successful logins after the failures.",
            "Verify activity with the account owner."
        ]

        action = (
            "Follow account protection procedures. "
            "Consider additional authentication controls "
            "if suspicious activity is confirmed."
        )

    else:

        explanation = (
            f"The system identified {event}. "
            "Further investigation is required."
        )

        investigation = [
            "Review related security events.",
            "Check the source and timestamp.",
            "Correlate with other available logs."
        ]

        action = (
            "Follow your organisation's security "
            "investigation procedures."
        )

    # Create final analysis report

    return {
        "Severity": severity,
        "Username": username,
        "Source IP": ip,
        "Failed Attempts": attempts,
        "Alert": event,
        "Explanation": explanation,
        "Investigation": investigation,
        "Recommended Action": action,
        "Status": "Requires investigation"
    }

