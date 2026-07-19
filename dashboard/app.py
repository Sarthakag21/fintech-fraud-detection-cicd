import streamlit as st
from services.api import get_dashboard_data
from components.sidebar import render_sidebar
from components.cards import render_cards
from components.alerts import render_alerts
from components.tables import render_table
import pandas as pd
from streamlit_autorefresh import st_autorefresh
from components.charts import render_charts, render_second_row

st_autorefresh(interval=5000, key="dashboard_refresh")

st.set_page_config(
    page_title="FinTech Fraud Detection",
    page_icon="💳",
    layout="wide"
)

def load_css():
    with open("style.css") as f:
        st.markdown(
            f"<style>{f.read()}</style>",
            unsafe_allow_html=True
        )

load_css()
render_sidebar()

st.markdown(
    """
        <div class='main-title'>
        💳 FinTech Fraud Detection Platform
        </div>

        <div class='subtitle'>
        Azure Event Hub • Databricks • Delta Lake • Structured Streaming
        </div>
    """,
    unsafe_allow_html=True
)

df = get_dashboard_data()

if df.empty:
    st.warning("No dashboard data found.")
    st.stop()

render_cards(df)
st.divider()
render_alerts(df)
st.divider()
render_charts(df)
st.divider()
render_second_row(df)
st.divider()
render_table(df)