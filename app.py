
import streamlit as st
import pandas as pd

# Website configuration
st.set_page_config(
    page_title="CyberGuard AI",
    page_icon="🛡️",
    layout="wide"
)

# Website heading
st.title("🛡️ CyberGuard AI")
st.subheader("AI-Powered Cybersecurity Analysis Platform")

st.write(
    "Monitor security events, analyse logs "
    "and identify suspicious activities."
)

st.divider()

# Sidebar navigation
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

# Dashboard
if page == "Dashboard":

    st.header("Security Dashboard")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Events", "0")
    col2.metric("Threat Alerts", "0")
    col3.metric("Critical Alerts", "0")

    st.info(
        "Welcome to CyberGuard AI. "
        "Upload security logs to begin analysis."
    )

# Log Analyzer
elif page == "Log Analyzer":

    st.header("Security Log Analyzer")

    uploaded_file = st.file_uploader(
        "Upload your CSV security log",
        type=["csv"]
    )

    if uploaded_file is not None:
        try:
            data = pd.read_csv(uploaded_file)

            st.success("File uploaded successfully!")

            st.write("Uploaded Security Events")
            st.dataframe(data, use_container_width=True)

            st.write("Total records:", len(data))

        except Exception:
            st.error("Unable to read this CSV file.")

# Threat Detection

elif page == "Threat Detection":

    from detector import detect_threats

    st.header("Threat Detection")

    uploaded_file = st.file_uploader(
        "Upload security logs",
        type=["csv"],
        key="threat_upload"
    )

    if uploaded_file is not None:

        try:
            data = pd.read_csv(uploaded_file)

            alerts = detect_threats(data)

            st.subheader("Detection Results")

            if alerts.empty:
                st.success("No matching suspicious patterns detected.")

            else:
                st.dataframe(
                    alerts,
                    use_container_width=True
                )

                st.metric(
                    "Threat Alerts",
                    len(alerts)
                )

        except Exception as e:
            st.error(f"Analysis error: {e}")

# AI Assistant
elif page == "AI Assistant":

    from analyzer import explain_threat
    from detector import detect_threats

    st.header("🤖 AI Security Assistant")

    st.write(
        "Upload security logs to receive "
        "automated security explanations."
    )

    uploaded_file = st.file_uploader(
        "Upload CSV security logs",
        type=["csv"],
        key="assistant_upload"
    )

    if uploaded_file is not None:

        try:
            data = pd.read_csv(uploaded_file)

            alerts = detect_threats(data)

            st.subheader("Security Analysis")

            st.metric("Total Security Events", len(data))
            st.metric("Detected Alerts", len(alerts))

            if alerts.empty:

                st.success(
                    "No matching suspicious patterns detected."
                )

            else:

                for index, alert in alerts.iterrows():

                    result = explain_threat(alert.to_dict())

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

                    st.write("**Source IP:**", result["Source IP"])

                    st.write("### 🔍 Security Explanation")

                    st.write(result["Explanation"])

                    st.write("### 🛡️ Investigation Steps")

                    for item in result["Investigation"]:
                        st.markdown(f"- {item}")

                    st.write("### ✅ Recommended Action")

                    st.info(result["Recommended Action"])

                    st.caption(result["Status"])

        except Exception as e:

            st.error(f"Analysis error: {e}")

# Reports
elif page == "Reports":

    st.header("Security Reports")
    st.info("Report generation will be added in a later step.")

st.divider()

st.caption(
    "CyberGuard AI | Educational cybersecurity project"
)
