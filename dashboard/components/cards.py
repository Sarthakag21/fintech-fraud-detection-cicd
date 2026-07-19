import pandas as pd
import streamlit as st

def render_cards(df):

    total = len(df)
    fraud = len(df[df["fraud_status"]=="HIGH RISK"])
    amount = df["amount"].sum()
    risk = round(df["fraud_score"].mean(),1)

    # Highest Transaction
    highest_amount = int(df["amount"].max())

    # ---------------- Top Merchant ----------------
    merchant_counts = df["merchant_id"].value_counts()
    top_merchant = merchant_counts.idxmax()
    top_merchant_count = merchant_counts.max()

    # ---------------- Top City ----------------
    city_counts = df["transaction_city"].value_counts()
    top_city = city_counts.idxmax()
    top_city_count = city_counts.max()

    # ---------------- Top Payment ----------------
    payment_counts = df["payment_mode"].value_counts()
    top_payment = payment_counts.idxmax()
    top_payment_count = payment_counts.max()
    top_payment_percent = (
        top_payment_count / len(df) * 100
    )

    cards = [
        ("💳", "Transactions", f"{total:,}", "🟢 Live"),
        ("🚨", "Fraud Alerts", fraud, "🚨 Auto Monitoring"),
        ("💰", "Amount", f"₹ {amount:,.0f}", "💰 Streaming"),
        ("🛡️", "Avg Risk", risk, "⚡ Real-Time"),
        ("💸", "Highest Txn", f"₹ {highest_amount:,.0f}", "Maximum"),
        (
            "🏪",
            "Top Merchant",
            top_merchant,
            f"{top_merchant_count} Transactions"
        ),
        (
            "🌍",
            "Top City",
            top_city,
            f"{top_city_count} Transactions"
        ),
        (
            "💳",
            "Top Payment",
            top_payment,
            f"{top_payment_percent:.0f}% Usage"
        )
    ]

    row1 = st.columns(4)
    st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)
    row2 = st.columns(4)

    for col, card in zip(row1, cards[:4]):
        icon, title, value, footer = card
        with col:
            st.markdown(
                f"""
                    <div class="kpi-card">
                        <div class="kpi-icon">{icon}</div>
                        <div class="kpi-title">{title}</div>
                        <div class="kpi-value">{value}</div>
                        <div class="kpi-change">{footer}</div>
                    </div>
                """, 
                unsafe_allow_html=True
            )

    for i, (col, card) in enumerate(zip(row2, cards[4:])):
        icon, title, value, footer = card
        value_size = "26px"
        with col:
            st.markdown(
                f"""
                    <div class="kpi-card">
                        <div class="kpi-icon">{icon}</div>
                        <div class="kpi-title">{title}</div>
                        <div class="kpi-value" style="font-size:{value_size};">{value}</div>
                        <div class="kpi-change">{footer}</div>
                    </div>
                """, 
                unsafe_allow_html=True
            )