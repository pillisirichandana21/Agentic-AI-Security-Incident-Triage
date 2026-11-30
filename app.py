import streamlit as st
from incident_engine import analyze_incident

st.set_page_config(
    page_title="AI Security Incident Triage",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ Agentic AI Security Incident Triage Assistant")

st.write(
    "Analyze reported security incidents, identify risk levels, "
    "and receive recommended security actions."
)

st.info(
    "This prototype uses keyword-based rules. "
    "All risk classifications require human review."
)

st.subheader("Report a Security Incident")

description = st.text_area(
    "Describe the security incident:",
    placeholder="Example: An employee received a suspicious phishing email."
)

if st.button("Analyze Incident"):
    if description.strip():
        result = analyze_incident(description)

        st.subheader("Incident Analysis")

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Risk Level", result["risk_level"])

        with col2:
            st.metric("Risk Score", f'{result["risk_score"]}/100')

        st.subheader("Recommended Security Action")
        st.success(result["recommended_action"])

        st.subheader("Incident Details")
        st.write(result["incident"])
    else:
        st.warning("Please describe an incident first.")

st.divider()
st.caption("Week 4 Internship Project | Security Incident Triage Assistant")
