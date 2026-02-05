"""
Dashboard View - Main trading overview
"""
import streamlit as st
import pandas as pd
import yfinance as yf
from datetime import datetime, timedelta

def show_dashboard():
    """Display the main dashboard"""
    
    # Header
    st.markdown('<p class="main-header">📊 Dashboard</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Market overview and key metrics</p>', unsafe_allow_html=True)
    st.markdown("---")
    
    # Watchlist selector
    col1, col2, col3 = st.columns([2, 1, 1])
    
    with col1:
        symbols = st.multiselect(
            "Watchlist",
            ["AAPL", "GOOGL", "MSFT", "AMZN", "TSLA", "NVDA", "META", "NFLX", "SPY", "QQQ"],
            default=["AAPL", "TSLA", "NVDA"],
            placeholder="Select symbols..."
        )
    
    with col2:
        timeframe = st.selectbox(
            "Timeframe",
            ["1D", "1W", "1M", "3M", "6M", "1Y"],
            index=2
        )
    
    with col3:
        st.metric("Market Status", "🟢 Open", "+1.2%")
    
    # Metrics row
    if symbols:
        st.markdown("### Key Metrics")
        metric_cols = st.columns(min(len(symbols), 4))
        
        for idx, symbol in enumerate(symbols[:4]):
            with metric_cols[idx]:
                try:
                    ticker = yf.Ticker(symbol)
                    info = ticker.info
                    current_price = info.get('currentPrice', info.get('regularMarketPrice', 0))
                    prev_close = info.get('previousClose', 0)
                    change = ((current_price - prev_close) / prev_close * 100) if prev_close else 0
                    
                    st.metric(
                        label=f"{symbol}",
                        value=f"${current_price:.2f}",
                        delta=f"{change:+.2f}%"
                    )
                except Exception as e:
                    st.metric(label=symbol, value="N/A", delta="Error")
    
    # Portfolio summary placeholder
    st.markdown("---")
    st.markdown("### Portfolio Summary")
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Value", "$124,532.45", "+2.3%")
    with col2:
        st.metric("Day P&L", "+$2,845.20", "+2.34%")
    with col3:
        st.metric("Open Positions", "12", "3 new")
    with col4:
        st.metric("Win Rate", "68.5%", "+5.2%")
    
    # Recent alerts
    st.markdown("---")
    st.markdown("### Recent Alerts")
    
    alerts = [
        {"time": "10:23 AM", "symbol": "AAPL", "type": "📈 Breakout", "message": "Resistance broken at $185.50"},
        {"time": "09:45 AM", "symbol": "TSLA", "type": "📉 Support", "message": "Bouncing off support at $240.00"},
        {"time": "09:12 AM", "symbol": "NVDA", "type": "⚠️ Volume", "message": "Unusual volume detected"},
    ]
    
    for alert in alerts:
        with st.container():
            cols = st.columns([1, 1, 2, 4])
            cols[0].write(alert["time"])
            cols[1].write(f"**{alert['symbol']}**")
            cols[2].write(alert["type"])
            cols[3].write(alert["message"])
