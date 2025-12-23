import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------------------------
# Page configuration
# ---------------------------------
st.set_page_config(
    page_title="Crypto Explorer",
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

st.title("🔍 Crypto Explorer")

st.markdown(
    """
    Explore **individual cryptocurrency performance** using historical data.
    Analyze price trends, moving averages, trading volume, and daily returns
    for a selected asset.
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
# Sidebar controls
# ---------------------------------
st.sidebar.header("Explorer Filters")

coin_list = sorted(df["coin_name"].unique())

selected_coin = st.sidebar.selectbox(
    "Select Cryptocurrency",
    coin_list
)

date_range = st.sidebar.date_input(
    "Select Date Range",
    [
        df["date"].min(),
        df["date"].max()
    ]
)

# ---------------------------------
# Filter data
# ---------------------------------
coin_df = df[
    (df["coin_name"] == selected_coin) &
    (df["date"] >= pd.to_datetime(date_range[0])) &
    (df["date"] <= pd.to_datetime(date_range[1]))
].sort_values("date")

# ---------------------------------
# Key metrics
# ---------------------------------
latest_price = coin_df["price"].iloc[-1]
total_return = coin_df["cumulative_return"].iloc[-1]
avg_volatility = coin_df["volatility_7d"].mean()

col1, col2, col3 = st.columns(3)

col1.metric(
    "💵 Latest Price",
    f"${latest_price:,.2f}"
)

col2.metric(
    "📈 Cumulative Return",
    f"{total_return:.2%}"
)

col3.metric(
    "⚡ Avg 7D Volatility",
    f"{avg_volatility:.2%}"
)

st.divider()

# ---------------------------------
# Price trend with moving averages
# ---------------------------------
fig_price = px.line(
    coin_df,
    x="date",
    y=["price", "price_ma7", "price_ma30"],
    title=f"{selected_coin} Price Trend with Moving Averages",
    labels={"value": "Price", "variable": "Metric"}
)

st.plotly_chart(fig_price, use_container_width=True)

# ---------------------------------
# Volume trend
# ---------------------------------
fig_volume = px.bar(
    coin_df,
    x="date",
    y="volume",
    title=f"{selected_coin} Daily Trading Volume",
    labels={"volume": "Volume"}
)

st.plotly_chart(fig_volume, use_container_width=True)

# ---------------------------------
# Daily return analysis
# ---------------------------------
fig_returns = px.bar(
    coin_df,
    x="date",
    y="daily_return",
    title=f"{selected_coin} Daily Returns",
    labels={"daily_return": "Daily Return"}
)

st.plotly_chart(fig_returns, use_container_width=True)

# ---------------------------------
# Insight box
# ---------------------------------
st.info(
    f"""
    **Insights for {selected_coin}:**
    - Price trends combined with moving averages help identify momentum shifts.
    - Volume spikes often coincide with strong price movements.
    - Volatility highlights the risk associated with short-term fluctuations.
    """
)
