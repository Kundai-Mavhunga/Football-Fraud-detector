"""Premier League Forward Fraud Detector - entry point.  Run: streamlit run app.py"""
import streamlit as st

st.set_page_config(page_title="Finishing Fraud Detector", page_icon="⚽", layout="wide")

from src.theme import inject_css  # noqa: E402

inject_css()

pages = [
    st.Page("views/dashboard.py", title="Dashboard", icon="📊", default=True),
    st.Page("views/player_analysis.py", title="Player Analysis", icon="🔎"),
    st.Page("views/finishing_analysis.py", title="Finishing Analysis", icon="🎯"),
    st.Page("views/model_insights.py", title="Model Insights", icon="🤖"),
    st.Page("views/about.py", title="About the Project", icon="📘"),
]
nav = st.navigation(pages)

with st.sidebar:
    st.caption("2025/26 Premier League forwards · saved dataset from xg-edge.com · not live data")

nav.run()
