#Initialization of etl pipeline and exceution of sql scripts

from utils.startup import initialize
initialize()

#Initialization of streamlit UI and dashboard preps

import streamlit as st
from dashboard.home import show as home
from dashboard.admissions import show as admissions
from dashboard.academics import show as academics
from dashboard.placements import show as placements
from dashboard.cross_funnel import show as cross_funnel
from dashboard.ask_cohortiq import show as ask_ai

st.set_page_config(
    page_title="CohortIQ",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)


st.sidebar.title("🎓 CohortIQ")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Navigation",
    (
        "🏠 Executive Dashboard",
        "🎓 Admissions",
        "📚 Academics",
        "💼 Placements",
        "🔄 Cross Funnel",
        "🤖 Ask CohortIQ"
    )
)

st.sidebar.markdown("---")
st.sidebar.caption("Version 1.0")
st.sidebar.caption("Student Lifecycle Analytics")


if page == "🏠 Executive Dashboard":
    home()

elif page == "🎓 Admissions":
    admissions()

elif page == "📚 Academics":
    academics()

elif page == "💼 Placements":
    placements()

elif page == "🔄 Cross Funnel":
    cross_funnel()
    
elif page == "🤖 Ask CohortIQ":
    ask_ai()