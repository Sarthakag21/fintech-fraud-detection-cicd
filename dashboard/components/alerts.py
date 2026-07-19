import streamlit as st
import pandas as pd

def render_alerts(df):

    high_risk = df[df["fraud_status"] == "HIGH RISK"]

    if high_risk.empty:
        st.success("✅ No High Risk Transactions Detected")
        st.info("Fraud Monitoring Engine is Healthy")
        return

    latest = (
        high_risk
        .sort_values("fraud_score", ascending=False)
        .iloc[0]
    )

    time = pd.to_datetime(latest["transaction_timestamp"])
    formatted_time = time.strftime("%d %b %Y %I:%M %p")

    st.markdown("## 🚨 Fraud Incident Center")
    st.caption("Highest Priority Fraud Incident Identified by Real-Time Risk Engine")

    st.markdown(
        f"""
            <div style="
            background:#3b0d16;
            border-left:6px solid #ef4444;
            padding:25px;
            border-radius:15px;
            box-shadow:0px 4px 20px rgba(239,68,68,.25);
            ">

            <h3 style="color:#ff6b6b;margin-bottom:15px;">
            🚨 HIGH RISK INCIDENT
            </h3>

            <table style="width:100%;font-size:17px;">

            <tr>
            <td><b>Transaction ID</b></td>
            <td>{latest['transaction_id']}</td>
            </tr>

            <tr>
            <td><b>Merchant</b></td>
            <td>{latest['merchant_id']}</td>
            </tr>

            <tr>
            <td><b>User</b></td>
            <td>{latest['user_id']}</td>
            </tr>

            <tr>
            <td><b>City</b></td>
            <td>{latest['transaction_city']}</td>
            </tr>

            <tr>
            <td><b>Payment Mode</b></td>
            <td>{latest['payment_mode']}</td>
            </tr>

            <tr>
            <td><b>Amount</b></td>
            <td style="color:#22c55e;font-weight:bold;">
            ₹ {latest['amount']:,.0f}
            </td>
            </tr>

            <tr>
            <td><b>Fraud Score</b></td>
            <td style="color:#ef4444;font-weight:bold;">
            {latest['fraud_score']} / 100
            </td>
            </tr>

            <tr>
            <td><b>Status</b></td>
            <td style="color:#ef4444;font-weight:bold;">
            {latest['fraud_status']}
            </td>
            </tr>

            <tr>
            <td><b>Reason</b></td>
            <td>{latest['fraud_reason']}</td>
            </tr>

            <tr>
            <td><b>Time</b></td>
            <td>{formatted_time}</td>
            </tr>

            </table>

            </div>
        """,
        unsafe_allow_html=True
    )

    st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)
    st.markdown("### 🚨 Active High Risk Transactions")

    cols = [
        "transaction_id",
        "transaction_city",
        "payment_mode",
        "amount",
        "fraud_score"
    ]

    def highlight(_):
        return ['background-color:#5a0b12'] * len(_)

    st.dataframe(
        high_risk[cols]
        .style.apply(highlight, axis=1),
        use_container_width=True
    )