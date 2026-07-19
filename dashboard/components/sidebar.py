import streamlit as st
from datetime import datetime

def render_sidebar():
    st.sidebar.image(
        "https://img.icons8.com/color/96/bank-card-back-side.png",
        width=70
    )

    st.sidebar.title("Operations Center")
    st.sidebar.success("🟢 Pipeline Running")
    st.sidebar.divider()
    st.sidebar.markdown("### Azure Stack")
    st.sidebar.write("⚡ Event Hub")
    st.sidebar.write("📂 ADLS Gen2")
    st.sidebar.write("🔥 Databricks")
    st.sidebar.write("🚀 ADF")
    st.sidebar.write("📊 Streamlit")
    st.sidebar.divider()
    st.sidebar.markdown("### Last Refresh")
    st.sidebar.info(
        datetime.now().strftime("%d %b %Y\n%I:%M:%S %p")
    )