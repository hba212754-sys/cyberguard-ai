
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

    st.header("AI Security Assistant")
    st.info("AI explanations will be added in a later step.")

# Reports
elif page == "Reports":

    st.header("Security Reports")
    st.info("Report generation will be added in a later step.")

st.divider()

st.caption(
    "CyberGuard AI | Educational cybersecurity project"
)
