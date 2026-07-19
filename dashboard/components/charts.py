import streamlit as st
import plotly.express as px

# ----------------------------------------------------
# Common Plotly Theme
# ----------------------------------------------------

def apply_theme(fig):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#111827",
        plot_bgcolor="#111827",
        font=dict(color="white"),
        margin=dict(l=20, r=20, t=40, b=20),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        )
    )

    fig.update_xaxes(
        showgrid=False,
        zeroline=False
    )

    fig.update_yaxes(
        gridcolor="rgba(255,255,255,0.08)",
        zeroline=False
    )

    return fig

# ----------------------------------------------------
# First Row
# ----------------------------------------------------

def render_charts(df):
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("🌍 Transactions by City")
        city_df = (
            df.groupby("transaction_city")["amount"]
            .sum()
            .reset_index()
            .sort_values("amount", ascending=False)
        )

        fig = px.bar(
            city_df,
            x="transaction_city",
            y="amount",
            color="amount",
            color_continuous_scale="Blues",
            text_auto=".2s"
        )

        fig.update_traces(textposition="outside")

        fig.update_layout(height=420)

        st.plotly_chart(
            apply_theme(fig),
            use_container_width=True,
            key="city_chart"
        )

    with col2:
        st.subheader("💳 Payment Distribution")
        payment_df = (
            df.groupby("payment_mode")
            .size()
            .reset_index(name="count")
        )

        fig = px.pie(
            payment_df,
            names="payment_mode",
            values="count",
            hole=.60,
            color_discrete_sequence=px.colors.sequential.Blues_r
        )

        fig.update_traces(
            textposition="inside",
            textinfo="percent+label"
        )

        fig.update_layout(height=420)

        st.plotly_chart(
            apply_theme(fig),
            use_container_width=True,
            key="payment_chart"
        )


# ----------------------------------------------------
# Second Row
# ----------------------------------------------------

def render_second_row(df):
    col1, col2 = st.columns(2)
    with col1:
        st.subheader("📈 Fraud Score Distribution")
        fig = px.histogram(
            df,
            x="fraud_score",
            nbins=10,
            color_discrete_sequence=["#38BDF8"]
        )

        fig.update_layout(height=400)

        st.plotly_chart(
            apply_theme(fig),
            use_container_width=True,
            key="fraud_score_chart"
        )

    with col2:
        st.subheader("🚨 Fraud Status")
        status_df = (
            df.groupby("fraud_status")
            .size()
            .reset_index(name="count")
        )

        fig = px.pie(
            status_df,
            names="fraud_status",
            values="count",
            hole=.60,
            color_discrete_map={
                "HIGH RISK":"#EF4444",
                "MEDIUM RISK":"#F59E0B",
                "LOW RISK":"#10B981"
            }
        )

        fig.update_traces(textinfo="percent+label")

        fig.update_layout(height=400)

        st.plotly_chart(
            apply_theme(fig),
            use_container_width=True,
            key="fraud_status_chart"
        )