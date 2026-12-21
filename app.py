import streamlit as st
import pandas as pd

from detector import detect_threats
from analyzer import explain_threat
from report import generate_report




# WEBSITE CONFIGURATION

st.set_page_config(
    page_title="CyberGuard AI",
    page_icon="🛡️",
    layout="wide"
)


# WEBSITE HEADER

st.title("🛡️ CyberGuard AI")

st.subheader(
    "AI-Powered Cybersecurity Analysis Platform"
)

st.write(
    "Monitor security events, analyse logs "
    "and identify suspicious activities."
)

st.divider()


# CENTRAL SECURITY LOG MANAGER

st.sidebar.subheader("📂 Security Log Manager")

uploaded_file = st.sidebar.file_uploader(
    "Upload CSV security logs",
    type=["csv"],
    key="central_security_upload"
)

data = None
alerts = None

if uploaded_file is not None:

    try:

        data = pd.read_csv(uploaded_file)

        required_columns = [
            "Username",
            "Source IP",
            "Event"
        ]

        if not all(
            column in data.columns
            for column in required_columns
        ):

            st.sidebar.error(
                "CSV requires Username, Source IP and Event columns."
            )

            data = None

        else:

            alerts = detect_threats(data)

            st.sidebar.success(
                f"{len(data)} events loaded successfully."
            )

    except Exception as e:

        st.sidebar.error(
            f"Unable to analyse file: {e}"
        )

        data = None
        alerts = None


# NAVIGATION

st.sidebar.divider()

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Module",
    [
        "Dashboard",
        "Log Analyzer",
        "Threat Detection",
        "AI Assistant",
        "Reports"
    ]
)


# DASHBOARD

if page == "Dashboard":

    st.header("📊 Security Analytics Dashboard")

    if data is not None:

        total_events = len(data)

        failed_logins = (
            data["Event"].astype(str).str.strip().str.lower()
            == "failed login"
        ).sum()

        total_alerts = len(alerts)

        high_alerts = (
            alerts["Severity"] == "High"
        ).sum() if not alerts.empty else 0

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Total Events", total_events)

        col2.metric("Failed Logins", int(failed_logins))

        col3.metric("Threat Alerts", total_alerts)

        col4.metric("High Alerts", int(high_alerts))

        st.divider()

        st.subheader("Login Activity")

        st.bar_chart(
            data["Event"].value_counts()
        )

        st.subheader("Threat Severity Distribution")

        if not alerts.empty:

            st.bar_chart(
                alerts["Severity"].value_counts()
            )

        else:

            st.info("No matching threat alerts detected.")

        st.subheader("Security Event Records")

        st.dataframe(
            data,
            use_container_width=True
        )

        st.subheader("Detected Threats")

        if not alerts.empty:

            st.dataframe(
                alerts,
                use_container_width=True
            )

        else:

            st.success("No matching suspicious patterns detected.")

    else:

        st.info(
            "Upload a CSV security log using the sidebar "
            "to view your dashboard."
        )


# LOG ANALYZER

elif page == "Log Analyzer":

    st.header("🔍 Security Log Analyzer")

    if data is not None:

        st.success("Security logs loaded successfully!")

        st.write("Total records:", len(data))

        st.dataframe(
            data,
            use_container_width=True
        )

    else:

        st.info("Upload security logs using the sidebar.")


# THREAT DETECTION

elif page == "Threat Detection":

    st.header("🚨 Threat Detection")

    if data is not None:

        st.subheader("Detection Results")

        if alerts.empty:

            st.success(
                "No matching suspicious patterns detected."
            )

        else:

            st.metric(
                "Total Threat Alerts",
                len(alerts)
            )

            st.dataframe(
                alerts,
                use_container_width=True
            )

    else:

        st.info("Upload security logs using the sidebar.")


# AI SECURITY ASSISTANT

elif page == "AI Assistant":

    st.header("🤖 AI Security Assistant")

    if data is not None:

        st.metric("Total Security Events", len(data))

        st.metric("Detected Alerts", len(alerts))

        if alerts.empty:

            st.success(
                "No matching suspicious patterns detected."
            )

        else:

            for index, alert in alerts.iterrows():

                result = explain_threat(
                    alert.to_dict()
                )

                st.divider()

                st.subheader(
                    f"Security Alert {index + 1}"
                )

                severity = result["Severity"]

                if severity in ["High", "Critical"]:

                    st.error(f"Severity: {severity}")

                elif severity == "Medium":

                    st.warning(f"Severity: {severity}")

                else:

                    st.info(f"Severity: {severity}")

                col1, col2 = st.columns(2)

                col1.metric(
                    "Username",
                    result["Username"]
                )

                col2.metric(
                    "Failed Attempts",
                    result["Failed Attempts"]
                )

                st.write(
                    "**Source IP:**",
                    result["Source IP"]
                )

                st.subheader("🔍 Security Explanation")

                st.write(result["Explanation"])

                st.subheader("🛡️ Investigation Steps")

                for item in result["Investigation"]:

                    st.markdown(f"- {item}")

                st.subheader("✅ Recommended Action")

                st.info(result["Recommended Action"])

                st.caption(result["Status"])

    else:

        st.info("Upload security logs using the sidebar.")





# REPORT GENERATOR

elif page == "Reports":

    st.header("📄 Security Report Generator")

    if data is not None:

        report_content = generate_report(
            data,
            alerts
        )

        st.success("Security report generated!")

        st.text_area(
            "Report Preview",
            report_content,
            height=350
        )

        st.download_button(
            label="Download Security Report",
            data=report_content,
            file_name="cyberguard_security_report.txt",
            mime="text/plain"
        )

    else:

        st.info("Upload security logs using the sidebar.")


# FOOTER

st.divider()

st.caption(
    "CyberGuard AI | Educational cybersecurity project"
)
