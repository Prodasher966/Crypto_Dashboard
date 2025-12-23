import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np

# ---------------------------------
# Page configuration
# ---------------------------------
st.set_page_config(
    page_title="Portfolio Simulator",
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

st.title("📊 Portfolio Simulator")

st.markdown(
    """
    Simulate and analyze a **crypto portfolio** using historical data.
    Select assets, assign weights, and evaluate portfolio performance,
    risk, and drawdowns over time.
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
# Sidebar inputs
# ---------------------------------
st.sidebar.header("Portfolio Configuration")

coin_options = sorted(df["coin_name"].unique())

selected_coins = st.sidebar.multiselect(
    "Select Cryptocurrencies",
    coin_options,
    default=["Bitcoin", "Ethereum"] if "Bitcoin" in coin_options else coin_options[:2]
)

initial_investment = st.sidebar.number_input(
    "Initial Investment ($)",
    min_value=1000,
    value=10000,
    step=1000
)

date_range = st.sidebar.date_input(
    "Select Date Range",
    [df["date"].min(), df["date"].max()]
)

st.sidebar.markdown("### Asset Weights (%)")

weights = {}
remaining_weight = 100

for coin in selected_coins:
    weight = st.sidebar.slider(
        coin,
        min_value=0,
        max_value=remaining_weight,
        value=int(100 / len(selected_coins)),
        step=5
    )
    weights[coin] = weight
    remaining_weight -= weight

total_weight = sum(weights.values())

if total_weight != 100:
    st.sidebar.warning("⚠️ Total portfolio weight must sum to 100%.")

# ---------------------------------
# Portfolio calculation
# ---------------------------------
if selected_coins and total_weight == 100:

    portfolio_df = df[
        (df["coin_name"].isin(selected_coins)) &
        (df["date"] >= pd.to_datetime(date_range[0])) &
        (df["date"] <= pd.to_datetime(date_range[1]))
    ][["date", "coin_name", "daily_return"]]

    # Pivot daily returns
    returns_pivot = portfolio_df.pivot_table(
    index="date",
    columns="coin_name",
    values="daily_return",
    aggfunc="mean"
    ).fillna(0)
    returns_pivot = returns_pivot.sort_index()

    # Weight vector
    weight_array = np.array(
        [weights[coin] / 100 for coin in returns_pivot.columns]
    )

    # Portfolio daily return
    returns_pivot["portfolio_return"] = returns_pivot.dot(weight_array)

    # Portfolio value
    returns_pivot["portfolio_value"] = (
        initial_investment * (1 + returns_pivot["portfolio_return"]).cumprod()
    )

    # Drawdown calculation
    cumulative_max = returns_pivot["portfolio_value"].cummax()
    returns_pivot["drawdown"] = (
        returns_pivot["portfolio_value"] - cumulative_max
    ) / cumulative_max

    # Metrics
    cumulative_return = (
        returns_pivot["portfolio_value"].iloc[-1] / initial_investment - 1
    )

    annualized_volatility = (
        returns_pivot["portfolio_return"].std() * np.sqrt(252)
    )

    sharpe_ratio = (
        returns_pivot["portfolio_return"].mean() /
        returns_pivot["portfolio_return"].std()
    ) * np.sqrt(252)

    # ---------------------------------
    # KPI section
    # ---------------------------------
    col1, col2, col3 = st.columns(3)

    col1.metric(
        "📈 Cumulative Return",
        f"{cumulative_return:.2%}"
    )

    col2.metric(
        "⚡ Annualized Volatility",
        f"{annualized_volatility:.2%}"
    )

    col3.metric(
        "📊 Sharpe Ratio",
        f"{sharpe_ratio:.2f}"
    )

    st.divider()

    # ---------------------------------
    # Portfolio value chart
    # ---------------------------------
    fig_value = px.line(
        returns_pivot,
        x=returns_pivot.index,
        y="portfolio_value",
        title="Portfolio Value Over Time",
        labels={"portfolio_value": "Portfolio Value ($)"}
    )

    st.plotly_chart(fig_value, use_container_width=True)

    # ---------------------------------
    # Drawdown chart
    # ---------------------------------
    fig_drawdown = px.area(
        returns_pivot,
        x=returns_pivot.index,
        y="drawdown",
        title="Portfolio Drawdown Over Time",
        labels={"drawdown": "Drawdown"}
    )

    st.plotly_chart(fig_drawdown, use_container_width=True)

    # ---------------------------------
    # Return distribution
    # ---------------------------------
    fig_dist = px.histogram(
        returns_pivot,
        x="portfolio_return",
        nbins=50,
        title="Distribution of Portfolio Daily Returns",
        labels={"portfolio_return": "Daily Return"}
    )

    st.plotly_chart(fig_dist, use_container_width=True)

    # ---------------------------------
    # Insight box
    # ---------------------------------
    st.info(
        """
        **Insights:**
        - Portfolio value reflects compounded daily performance.
        - Drawdowns highlight periods of peak-to-trough decline.
        - Sharpe ratio indicates risk-adjusted return efficiency.
        """
    )

else:
    st.warning("Please select assets and ensure total weight equals 100%.")
