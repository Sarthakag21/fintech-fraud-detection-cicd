import streamlit as st
from datetime import datetime

def render_table(df):

    st.subheader("📋 Live Transactions")

    search = st.text_input(
        "🔍 Search Transaction ID",
        placeholder="Enter Transaction ID..."
    )

    table = df.copy()

    if search:
        table = table[
            table["transaction_id"]
            .astype(str)
            .str.contains(search, case=False)
        ]

    csv = table.to_csv(index=False)

    st.download_button(
        "📥 Download Report",
        data=csv,
        file_name="fraud_transactions.csv",
        mime="text/csv",
        use_container_width=True
    )

    cols = [
        "transaction_id",
        "transaction_city",
        "payment_mode",
        "amount",
        "fraud_score",
        "fraud_status",
        "fraud_reason"
    ]

    st.data_editor(
        table[cols],
        hide_index=True,
        disabled=True,
        use_container_width=True
    )