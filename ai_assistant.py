
import streamlit as st
from openai import OpenAI


def ask_chatgpt(question, security_context=""):

    try:

        api_key = st.secrets["OPENAI_API_KEY"]

        client = OpenAI(api_key=api_key)

        response = client.responses.create(
            model="gpt-4.1-mini",
            instructions=(
                "You are CyberGuard AI, a cybersecurity assistant. "
                "Explain security topics in simple language. "
                "Analyse provided security events carefully. "
                "Do not claim an attack is confirmed from limited logs. "
                "Give practical defensive investigation steps. "
                "Never request passwords, API keys or secret credentials."
            ),
            input=(
                f"Security context:\n{security_context}\n\n"
                f"User question:\n{question}"
            )
        )

        return response.output_text

    except Exception as e:

        return f"AI assistant error: {str(e)}"
