import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------------------------
# Page configuration
# ---------------------------------
st.set_page_config(
    page_title="Risk Analysis",
    layout="wide"
)
# ---------------------------------
# Side Bar Customization
# ---------------------------------
st.markdown(
    """
    <style>
    /* Sidebar spacing */
    section[data-testid="stSidebar"] ul {
        gap: 12px;
    }

    /* Sidebar text size */
    section[data-testid="stSidebar"] span {
        font-size: 16px;
    }

    /* Sidebar page labels spacing */
    section[data-testid="stSidebar"] li {
        margin-bottom: 10px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.title("⚠️ Risk & Volatility Analysis")

st.markdown(
    """
    This page focuses on **risk characteristics** of cryptocurrencies,
    analyzing volatility, average returns, and their relationship across assets.
    """
)

# ---------------------------------
# Data loading
# ---------------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("data/crypto_historical_365days.csv")
    df["date"] = pd.to_datetime(df["date"])
    return df

df = load_data()

# ---------------------------------
# Sidebar filters
# ---------------------------------
st.sidebar.header("Risk Filters")

top_n = st.sidebar.slider(
    "Select Top-N Cryptos by Market Cap Rank",
    min_value=10,
    max_value=100,
    value=30,
    step=10
)

date_range = st.sidebar.date_input(
    "Select Date Range",
    [df["date"].min(), df["date"].max()]
)

filtered_df = df[
    (df["market_cap_rank"] <= top_n) &
    (df["date"] >= pd.to_datetime(date_range[0])) &
    (df["date"] <= pd.to_datetime(date_range[1]))
]

# ---------------------------------
# Risk metrics per asset
# ---------------------------------
risk_metrics = (
    filtered_df
    .groupby("coin_name")
    .agg(
        avg_daily_return=("daily_return", "mean"),
        avg_volatility=("volatility_7d", "mean"),
        market_cap_rank=("market_cap_rank", "min")
    )
    .reset_index()
)

# ---------------------------------
# KPI section
# ---------------------------------
avg_market_volatility = risk_metrics["avg_volatility"].mean()
high_risk_assets = (risk_metrics["avg_volatility"] > avg_market_volatility).sum()

col1, col2 = st.columns(2)

col1.metric(
    "⚡ Avg Market Volatility",
    f"{avg_market_volatility:.2%}"
)

col2.metric(
    "🚨 High-Risk Assets Count",
    high_risk_assets
)

st.divider()

# ---------------------------------
# Risk vs Return scatter
# ---------------------------------
fig_scatter = px.scatter(
    risk_metrics,
    x="avg_volatility",
    y="avg_daily_return",
    size="market_cap_rank",
    color="market_cap_rank",
    hover_name="coin_name",
    title="Risk vs Return (Top Cryptocurrencies)",
    labels={
        "avg_volatility": "Average 7D Volatility",
        "avg_daily_return": "Average Daily Return"
    }
)

st.plotly_chart(fig_scatter, use_container_width=True)

# ---------------------------------
# Volatility ranking
# ---------------------------------
vol_rank = risk_metrics.sort_values(
    "avg_volatility", ascending=False
).head(10)

fig_bar = px.bar(
    vol_rank,
    x="coin_name",
    y="avg_volatility",
    title="Top 10 Most Volatile Cryptocurrencies",
    labels={"avg_volatility": "Average 7D Volatility"}
)

st.plotly_chart(fig_bar, use_container_width=True)

# ---------------------------------
# Insight box
# ---------------------------------
st.info(
    """
    **Insights:**
    - Higher volatility assets generally exhibit higher risk with inconsistent returns.
    - Market-cap rank influences stability, with larger assets often being less volatile.
    - Risk vs return analysis helps identify potential diversification candidates.
    """
)
