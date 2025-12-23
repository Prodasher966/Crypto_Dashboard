import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------------------------
# Page configuration
# ---------------------------------
st.set_page_config(
    page_title="Market Overview",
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

st.title("📈 Crypto Market Overview")

st.markdown(
    """
    This page provides a **high-level view of the crypto market** using
    historical daily data for the top 100 cryptocurrencies.

    Key highlights include overall market performance, top gainers & losers,
    and return distribution.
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
st.sidebar.header("Filters")

date_range = st.sidebar.date_input(
    "Select Date Range",
    [df["date"].min(), df["date"].max()]
)

filtered_df = df[
    (df["date"] >= pd.to_datetime(date_range[0])) &
    (df["date"] <= pd.to_datetime(date_range[1]))
]

# ---------------------------------
# Market-level metrics
# ---------------------------------
avg_daily_return = filtered_df["daily_return"].mean()
avg_volatility = filtered_df["volatility_7d"].mean()
total_market_cap = filtered_df.groupby("date")["market_cap"].sum().iloc[-1]

# ---------------------------------
# KPI Section
# ---------------------------------
col1, col2, col3 = st.columns(3)

col1.metric(
    "📊 Avg Daily Market Return",
    f"{avg_daily_return:.2%}"
)

col2.metric(
    "⚡ Avg 7D Volatility",
    f"{avg_volatility:.2%}"
)

col3.metric(
    "💰 Total Market Cap (Latest)",
    f"${total_market_cap/1e12:.2f} T"
)

st.divider()

# ---------------------------------
# Market trend over time
# ---------------------------------
market_trend = (
    filtered_df
    .groupby("date", as_index=False)["market_cap"]
    .sum()
)

fig_trend = px.line(
    market_trend,
    x="date",
    y="market_cap",
    title="Total Crypto Market Capitalization Over Time",
    labels={"market_cap": "Market Cap"}
)

st.plotly_chart(fig_trend, use_container_width=True)

# ---------------------------------
# Top gainers & losers
# ---------------------------------
latest_date = filtered_df["date"].max()
latest_data = filtered_df[filtered_df["date"] == latest_date]

top_gainers = latest_data.nlargest(5, "daily_return")
top_losers = latest_data.nsmallest(5, "daily_return")

col1, col2 = st.columns(2)

with col1:
    st.subheader("🚀 Top 5 Gainers (Latest Day)")
    st.dataframe(
        top_gainers[
            ["coin_name", "symbol", "daily_return"]
        ].style.format({"daily_return": "{:.2%}"})
    )

with col2:
    st.subheader("📉 Top 5 Losers (Latest Day)")
    st.dataframe(
        top_losers[
            ["coin_name", "symbol", "daily_return"]
        ].style.format({"daily_return": "{:.2%}"})
    )

st.divider()

# ---------------------------------
# Daily return distribution
# ---------------------------------
fig_dist = px.histogram(
    filtered_df,
    x="daily_return",
    nbins=50,
    title="Distribution of Daily Returns",
    labels={"daily_return": "Daily Return"}
)

st.plotly_chart(fig_dist, use_container_width=True)

# ---------------------------------
# Insight box
# ---------------------------------
st.info(
    """
    **Insights:**
    - The market shows noticeable volatility, reflected in the spread of daily returns.
    - Large positive and negative return tails highlight the high-risk nature of crypto assets.
    - Market capitalization trend helps identify overall bullish or bearish phases.
    """
)
