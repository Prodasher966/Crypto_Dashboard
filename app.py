import streamlit as st

# ---------------------------------
# App configuration
# ---------------------------------
st.set_page_config(
    page_title="Crypto Market Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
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


# ---------------------------------
# Dashboard Landing Page
# ---------------------------------
st.title("📊 Crypto Market Analytics & Portfolio Dashboard")

st.markdown(
    """
    Welcome to the **Crypto Market Analytics Dashboard (2025)**.

    This project provides an end-to-end analytical view of the cryptocurrency market,
    covering **market trends, asset-level analysis, portfolio simulation, risk assessment,
    and diversification insights** using historical data of the top 100 cryptocurrencies.
    """
)

st.divider()

# ---------------------------------
# What this dashboard offers
# ---------------------------------
st.subheader("🔍 What You Can Explore")

st.markdown(
    """
    - **Market Overview**: Macro-level trends and market capitalization movement  
    - **Crypto Explorer**: Deep dive into individual crypto performance  
    - **Portfolio Simulator**: Build and evaluate a custom crypto portfolio  
    - **Risk Analysis**: Volatility and risk-return relationships  
    - **Correlation Analysis**: Diversification and asset relationships  
    """
)

st.divider()

# ---------------------------------
# Dataset information
# ---------------------------------
st.subheader("📁 Dataset Information")

st.markdown(
    """
    - **Source**: Kaggle – Top 100 Cryptocurrencies Daily Price Data (2025)
    - **Records**: 36,500+ daily observations
    - **Key Features**:
        - Price, volume, market capitalization  
        - Daily returns, moving averages  
        - Volatility and cumulative returns  
    """
)

st.divider()

# ---------------------------------
# Navigation help
# ---------------------------------
st.subheader("🧭 How to Navigate")

st.info(
    """
    Use the **sidebar on the left** to navigate between different analytical pages.
    Each page focuses on a specific aspect of crypto market analysis.
    """
)

# ---------------------------------
# Footer
# ---------------------------------
st.caption(
    "📌 Educational project | Not financial advice"
)
