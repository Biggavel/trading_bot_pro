"""
Trading Bot Pro - Main Application
Streamlit-based modern trading interface
"""
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import yfinance as yf
from datetime import datetime, timedelta

# Page configuration
st.set_page_config(
    page_title="Trading Bot Pro",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS for modern look
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        color: #1f77b4;
        margin-bottom: 0;
    }
    .sub-header {
        font-size: 1.1rem;
        color: #666;
        margin-top: 0;
    }
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
    }
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        height: 3em;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar navigation
with st.sidebar:
    st.image("https://img.icons8.com/color/96/000000/stocks.png", width=60)
    st.title("Trading Bot Pro")
    st.markdown("---")
    
    page = st.radio(
        "Navigation",
        ["📊 Dashboard", "📈 Charts", "🔍 Pattern Quiz", "⚙️ Settings"],
        label_visibility="collapsed"
    )
    
    st.markdown("---")
    st.caption("v1.5.0 | Built with Streamlit")

# Main content based on selection
if page == "📊 Dashboard":
    from pages.dashboard import show_dashboard
    show_dashboard()
    
elif page == "📈 Charts":
    from pages.charts import show_charts
    show_charts()
    
elif page == "🔍 Pattern Quiz":
    from pages.pattern_quiz import show_pattern_quiz
    show_pattern_quiz()
    
elif page == "⚙️ Settings":
    from pages.settings import show_settings
    show_settings()
