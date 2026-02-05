"""
Settings View - Application configuration
"""
import streamlit as st
from datetime import datetime

def show_settings():
    """Display settings page"""
    
    st.markdown('<p class="main-header">⚙️ Settings</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Configure your trading bot</p>', unsafe_allow_html=True)
    st.markdown("---")
    
    # Tabs for different settings
    tab1, tab2, tab3, tab4 = st.tabs([
        "📊 Trading",
        "🔔 Notifications", 
        "🎨 Appearance",
        "🔐 API Keys"
    ])
    
    with tab1:
        st.markdown("### Trading Preferences")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.selectbox(
                "Default Timeframe",
                ["1m", "5m", "15m", "1h", "4h", "1D", "1W"],
                index=5
            )
            
            st.number_input(
                "Default Position Size ($)",
                min_value=100,
                max_value=100000,
                value=1000,
                step=100
            )
        
        with col2:
            st.selectbox(
                "Risk Level",
                ["Conservative", "Moderate", "Aggressive"],
                index=1
            )
            
            st.number_input(
                "Stop Loss (%)",
                min_value=0.5,
                max_value=20.0,
                value=2.0,
                step=0.5
            )
        
        st.markdown("### Indicators Default")
        
        ind_col1, ind_col2, ind_col3 = st.columns(3)
        
        with ind_col1:
            st.checkbox("Show SMA", value=True)
            st.checkbox("Show EMA", value=False)
        
        with ind_col2:
            st.checkbox("Show RSI", value=True)
            st.checkbox("Show MACD", value=False)
        
        with ind_col3:
            st.checkbox("Show Volume", value=True)
            st.checkbox("Show Bollinger Bands", value=False)
    
    with tab2:
        st.markdown("### Notification Settings")
        
        st.toggle("Enable Notifications", value=True)
        
        st.markdown("#### Alert Types")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.checkbox("Price Alerts", value=True)
            st.checkbox("Pattern Detection", value=True)
            st.checkbox("Indicator Signals", value=True)
        
        with col2:
            st.checkbox("News Alerts", value=False)
            st.checkbox("Earnings Reports", value=True)
            st.checkbox("Market Open/Close", value=False)
        
        st.markdown("#### Delivery Methods")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.checkbox("In-App", value=True, disabled=True)
        with col2:
            st.checkbox("Email", value=False)
        with col3:
            st.checkbox("Telegram", value=False)
    
    with tab3:
        st.markdown("### Appearance")
        
        st.radio(
            "Theme",
            ["Dark", "Light", "Auto"],
            index=0,
            horizontal=True
        )
        
        st.selectbox(
            "Chart Color Scheme",
            ["Default", "Red/Green", "Blue/Orange", "Monochrome"],
            index=0
        )
        
        st.slider(
            "Chart Refresh Rate (seconds)",
            min_value=5,
            max_value=300,
            value=60,
            step=5
        )
        
        st.checkbox("Show Extended Hours", value=False)
        st.checkbox("Compact Mode", value=False)
    
    with tab4:
        st.markdown("### API Configuration")
        
        st.warning("🔒 API keys are stored locally and encrypted")
        
        with st.expander("Data Providers"):
            st.text_input("Yahoo Finance API Key (optional)", type="password")
            st.text_input("Alpha Vantage API Key", type="password")
            st.text_input("Polygon.io API Key", type="password")
        
        with st.expander("Broker Integration"):
            st.selectbox(
                "Broker",
                ["None", "Alpaca", "TD Ameritrade", "Interactive Brokers", "Webull"],
                index=0
            )
            st.text_input("API Key", type="password")
            st.text_input("Secret Key", type="password")
        
        st.markdown("---")
        st.button("💾 Save Settings", type="primary", use_container_width=True)
    
    # About section
    st.markdown("---")
    st.markdown("### About")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.caption("Version: 1.5.0")
    with col2:
        st.caption(f"Last Updated: {datetime.now().strftime('%Y-%m-%d')}")
    with col3:
        st.caption("Built with ❤️ using Streamlit")
