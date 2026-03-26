import streamlit as st
import pandas as pd
import datetime
from typing import List, Dict

# ========== DUMMY DATA SOURCES ==========
# Replace these with live integrations as needed

# Top counters
stats = {
    "students_using_chatbot": 1028,
    "students_appointed_to_therapists": 130,
    "active_students": 1633,
    "form_response_rate": 63,  # in percent
}

# Recent appointments list
recent_appointments: List[Dict] = [
    {"name": "Phillip Ulrich", "therapist": "Dr. Sunil Verma", "datetime": "2025-09-18 22:51:53"},
    {"name": "James Jurasek", "therapist": "Dr. Asha Rao", "datetime": "2025-09-18 14:51:53"},
    {"name": "Candace Smith", "therapist": "Dr. Priya Kapoor", "datetime": "2025-09-18 13:51:53"},
    {"name": "Melinda Hathaway", "therapist": "Dr. Asha Rao", "datetime": "2025-09-18 12:51:53"},
    {"name": "Jennifer Skinnen", "therapist": "Dr. Asha Rao", "datetime": "2025-09-18 11:51:53"},
    {"name": "Daniel Terrance", "therapist": "Dr. Priya Kapoor", "datetime": "2025-09-17 04:51:53"},
    {"name": "Michael Campbell", "therapist": "Dr. Sunil Verma", "datetime": "2025-09-17 15:51:53"},
    {"name": "Cornelia Hicks", "therapist": "Dr. Asha Rao", "datetime": "2025-09-17 14:51:53"},
    # ...expand as needed
]

# Trends data (timeseries)
dates = pd.date_range(end="2025-09-18", periods=30, freq="D")
chart_df = pd.DataFrame({
    "date": dates,
    "chatbot_interactions": [50 + ((i*7)%23) for i in range(30)],
    "therapist_appointments": [30 + ((i*5)%15) for i in range(30)],
})

# ========== STREAMLIT LAYOUT ==========

st.set_page_config(page_title="MindNest Admin Dashboard", layout="wide")
st.title("MindNest – Admin Dashboard")

# ----- TOP METRICS -----
col1, col2, col3 = st.columns(3)
col1.metric("Students using chatbot", f"{stats['students_using_chatbot']}")
col2.metric("Students appointed to therapists", f"{stats['students_appointed_to_therapists']}")
col3.metric("Active students", f"{stats['active_students']}")

st.markdown("---")

# ----- RECENT APPOINTMENTS -----
st.subheader("Recent appointments")
appt_df = pd.DataFrame(recent_appointments)
appt_df["datetime"] = pd.to_datetime(appt_df["datetime"])
appt_df.sort_values("datetime", ascending=False, inplace=True)
st.table(appt_df.head(7)[["name", "therapist", "datetime"]])

# ----- INTERACTIONS / APPOINTMENTS TREND -----
st.subheader("Interactions & Appointments (last 30 days)")
chart_df = chart_df.sort_values("date")
chart_df.set_index("date", inplace=True)
st.line_chart(chart_df[["chatbot_interactions", "therapist_appointments"]])

st.markdown("---")

# ----- FORM RESPONSES -----
colg1, colg2 = st.columns([1,2])
with colg1:
    st.subheader("Form Responses")
    st.markdown(f"""
        <div style="display:flex; align-items:center; margin-top:1.5em;">
            <div style="font-size:3.6em; margin-right:22px; font-weight:bold; color:#3B7AF9;">{stats['form_response_rate']}%</div>
            <div>of students submitted screening form</div>
        </div>
    """, unsafe_allow_html=True)
    st.caption("Shows percent of students who submitted mental health screening forms. (Demo)")

# ----- NOTES & DEMO INFO -----
# st.markdown("""
# <hr>
# <small>
#   <b>Notes:</b> This dashboard is a full-stack template, ready to connect to real data backends. <br>
#   Replace the data sources (top counters, appointments, trends, etc) with calls to your APIs or database queries.<br>
#   The UI is customizable (add authentication, access control, export, and more as needed).
# </small>
# """, unsafe_allow_html=True)

# ---- OPTIONAL: Embed Chatbot (iframe/JS SDK etc) ----
#st.markdown("### Chatbot Demo (integrate via iframe or SDK here)")

# =============== END DASHBOARD ===============

# Additional features and production notes:
# - Add authentication and access controls for real deployment
# - Secure all sensitive data access (use environment variables, never hard-code secrets)
# - For live/production, connect metrics to your own API/DB (not static)
# - Add error/reporting/UI enhancements as required

