import streamlit as st
import pandas as pd
import plotly.express as px
from modules.database import init_db, save_scan, get_scans, clear_scans
from modules.text_analyzer import analyze_text
from modules.url_analyzer import analyze_url
from modules.recommendations import recommendations_for

st.set_page_config(page_title="ScamShield AI", page_icon="🛡️", layout="wide")
init_db()

st.markdown("""
<style>
.main {background: #0b1220;}
.block-container {padding-top: 2rem;}
[data-testid="stMetric"] {background: #151f32; padding: 16px; border-radius: 12px;}
</style>
""", unsafe_allow_html=True)

st.title("🛡️ ScamShield AI")
st.caption("Detect. Understand. Stay Protected. | AI-assisted digital scam awareness")

with st.sidebar:
    st.header("Navigation")
    page = st.radio("Go to", ["Dashboard", "Analyze content", "Scan history", "Cyber awareness"])
    st.divider()
    st.caption("Educational prototype. A result is an indicator, not proof of fraud.")

if page == "Dashboard":
    scans = get_scans()
    total = len(scans)
    high = sum(1 for x in scans if x["risk_level"] == "High")
    medium = sum(1 for x in scans if x["risk_level"] == "Medium")
    c1, c2, c3 = st.columns(3)
    c1.metric("Total scans", total)
    c2.metric("High-risk flags", high)
    c3.metric("Medium-risk flags", medium)
    st.subheader("Recent activity")
    if scans:
        df = pd.DataFrame(scans)
        st.dataframe(df[["created_at", "content_type", "risk_score", "risk_level"]].head(10),
                     use_container_width=True, hide_index=True)
        chart = df["risk_level"].value_counts().rename_axis("Risk level").reset_index(name="Scans")
        st.plotly_chart(px.bar(chart, x="Risk level", y="Scans", title="Scan results overview"),
                        use_container_width=True)
    else:
        st.info("No scans yet. Open **Analyze content** to run your first test.")

elif page == "Analyze content":
    st.subheader("Analyze a message or website")
    kind = st.radio("Choose content type", ["Message / Email", "Website URL"], horizontal=True)
    if kind == "Message / Email":
        content = st.text_area("Paste the message or email text", height=190,
                               placeholder="Example: You have won a prize. Pay a fee to claim it...")
        if st.button("Analyze message", type="primary"):
            if not content.strip():
                st.warning("Please enter some text first.")
            else:
                result = analyze_text(content)
                save_scan("Message / Email", content, result)
                st.session_state["last_result"] = result
                st.session_state["last_kind"] = "Message / Email"
    else:
        content = st.text_input("Enter website URL", placeholder="https://example.com")
        if st.button("Analyze URL", type="primary"):
            if not content.strip():
                st.warning("Please enter a URL first.")
            else:
                result = analyze_url(content)
                save_scan("Website URL", content, result)
                st.session_state["last_result"] = result
                st.session_state["last_kind"] = "Website URL"

    result = st.session_state.get("last_result")
    if result:
        st.divider()
        st.subheader("Analysis result")
        score = result["risk_score"]
        level = result["risk_level"]
        col1, col2 = st.columns([1, 2])
        col1.metric("Risk score", f"{score}/100", level)
        col2.progress(score / 100)
        if level == "High":
            st.error("High-risk indicators detected. Treat this content with caution.")
        elif level == "Medium":
            st.warning("Some suspicious indicators were detected. Verify independently.")
        else:
            st.success("Few risk indicators were detected. This does not guarantee safety.")
        st.markdown("**Why was it flagged?**")
        if result["reasons"]:
            for reason in result["reasons"]:
                st.write("• " + reason)
        else:
            st.write("No strong warning signs were found by this basic prototype.")
        st.markdown("**Recommended actions**")
        for tip in recommendations_for(result["reasons"], level):
            st.write("• " + tip)
        st.caption("This prototype uses transparent rules and a lightweight ML model. It can make mistakes.")

elif page == "Scan history":
    st.subheader("Previous scans")
    scans = get_scans()
    if scans:
        st.dataframe(pd.DataFrame(scans), use_container_width=True, hide_index=True)
        if st.button("Clear all scan history"):
            clear_scans()
            st.success("Local scan history cleared.")
            st.rerun()
    else:
        st.info("Your scan history is empty.")

else:
    st.subheader("Stay safer online")
    tips = [
        ("Pause before acting", "Scam messages often create urgency. Take time to verify unexpected requests."),
        ("Verify through official channels", "Visit an organization’s official website yourself instead of trusting a link in a message."),
        ("Protect private information", "Never share passwords, PINs, or one-time codes in response to an unsolicited message."),
        ("Question unexpected rewards", "Be cautious if a prize, job, or scholarship requires an upfront payment."),
        ("Check the sender carefully", "Look for misspellings, unusual sender addresses, and impersonation attempts."),
        ("Report suspicious activity", "Use the relevant platform's reporting feature or official cybercrime reporting channel.")
    ]
    for title, desc in tips:
        with st.expander(title):
            st.write(desc)
    st.info("In India, suspected cyber financial fraud can be reported through the official National Cyber Crime Reporting Portal: https://cybercrime.gov.in/")
