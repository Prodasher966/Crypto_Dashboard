import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------------------------
# Page configuration
# ---------------------------------
st.set_page_config(
    page_title="Correlation Analysis",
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

st.title("🔗 Correlation & Diversification Analysis")

st.markdown(
    """
    This page analyzes **relationships between cryptocurrencies** based on
    daily returns. Correlation analysis helps assess diversification potential
    within a crypto portfolio.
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
st.sidebar.header("Correlation Filters")

top_n = st.sidebar.slider(
    "Select Top-N Cryptos by Market Cap Rank",
    min_value=5,
    max_value=50,
    value=20,
    step=5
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
# Correlation computation
# ---------------------------------
returns_pivot = filtered_df.pivot_table(
    index="date",
    columns="coin_name",
    values="daily_return",
    aggfunc="mean"
)

# Drop coins with insufficient data
returns_pivot = returns_pivot.dropna(axis=1, how="any")

correlation_matrix = returns_pivot.corr()

# ---------------------------------
# Correlation heatmap
# ---------------------------------
fig_heatmap = px.imshow(
    correlation_matrix,
    text_auto=".2f",
    aspect="auto",
    color_continuous_scale="RdBu",
    title="Correlation Matrix of Daily Returns"
)

st.plotly_chart(fig_heatmap, use_container_width=True)

# ---------------------------------
# Average correlation ranking
# ---------------------------------
avg_corr = (
    correlation_matrix
    .abs()
    .mean()
    .sort_values()
    .reset_index()
)

avg_corr.columns = ["coin_name", "avg_absolute_correlation"]

fig_bar = px.bar(
    avg_corr,
    x="coin_name",
    y="avg_absolute_correlation",
    title="Average Absolute Correlation per Crypto",
    labels={"avg_absolute_correlation": "Avg |Correlation|"}
)

st.plotly_chart(fig_bar, use_container_width=True)

# ---------------------------------
# Insight box
# ---------------------------------
st.info(
    """
    **Insights:**
    - Highly correlated assets offer limited diversification benefits.
    - Lower average correlation suggests better diversification potential.
    - Correlation structures may change over time, emphasizing dynamic analysis.
    """
)
