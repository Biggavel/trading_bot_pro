"""
Charts View - Advanced charting with technical indicators
"""
import streamlit as st
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import yfinance as yf
import pandas as pd
import numpy as np

def calculate_sma(data, window):
    """Calculate Simple Moving Average"""
    return data['Close'].rolling(window=window).mean()

def calculate_ema(data, window):
    """Calculate Exponential Moving Average"""
    return data['Close'].ewm(span=window, adjust=False).mean()

def calculate_rsi(data, window=14):
    """Calculate Relative Strength Index"""
    delta = data['Close'].diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=window).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=window).mean()
    rs = gain / loss
    return 100 - (100 / (1 + rs))

def calculate_macd(data):
    """Calculate MACD"""
    ema_12 = data['Close'].ewm(span=12, adjust=False).mean()
    ema_26 = data['Close'].ewm(span=26, adjust=False).mean()
    macd = ema_12 - ema_26
    signal = macd.ewm(span=9, adjust=False).mean()
    histogram = macd - signal
    return macd, signal, histogram

def show_charts():
    """Display advanced charts with indicators"""
    
    st.markdown('<p class="main-header">📈 Technical Charts</p>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Advanced charting with indicators</p>', unsafe_allow_html=True)
    st.markdown("---")
    
    # Chart controls
    col1, col2, col3, col4 = st.columns([2, 1, 1, 1])
    
    with col1:
        symbol = st.text_input("Symbol", value="AAPL", max_chars=10).upper()
    
    with col2:
        period = st.selectbox(
            "Period",
            ["1mo", "3mo", "6mo", "1y", "2y", "5y"],
            index=3
        )
    
    with col3:
        interval = st.selectbox(
            "Interval",
            ["1d", "1wk", "1mo"],
            index=0
        )
    
    with col4:
        chart_type = st.selectbox(
            "Chart Type",
            ["Candlestick", "Line", "OHLC"],
            index=0
        )
    
    # Indicators
    st.markdown("### Indicators")
    
    ind_col1, ind_col2, ind_col3, ind_col4 = st.columns(4)
    
    with ind_col1:
        show_sma = st.checkbox("SMA", value=True)
        sma_period = st.number_input("SMA Period", min_value=5, max_value=200, value=20)
    
    with ind_col2:
        show_ema = st.checkbox("EMA", value=False)
        ema_period = st.number_input("EMA Period", min_value=5, max_value=200, value=20)
    
    with ind_col3:
        show_rsi = st.checkbox("RSI", value=False)
        rsi_period = st.number_input("RSI Period", min_value=5, max_value=50, value=14)
    
    with ind_col4:
        show_macd = st.checkbox("MACD", value=False)
    
    # Load data
    if st.button("Load Chart", type="primary"):
        with st.spinner("Loading data..."):
            try:
                ticker = yf.Ticker(symbol)
                data = ticker.history(period=period, interval=interval)
                
                if data.empty:
                    st.error(f"No data found for {symbol}")
                    return
                
                # Calculate indicators
                if show_sma:
                    data['SMA'] = calculate_sma(data, sma_period)
                if show_ema:
                    data['EMA'] = calculate_ema(data, ema_period)
                if show_rsi:
                    data['RSI'] = calculate_rsi(data, rsi_period)
                if show_macd:
                    data['MACD'], data['MACD_Signal'], data['MACD_Hist'] = calculate_macd(data)
                
                # Create subplots
                fig_rows = 1
                if show_rsi:
                    fig_rows += 1
                if show_macd:
                    fig_rows += 1
                
                row_heights = [0.6] if fig_rows == 1 else []
                if show_rsi:
                    row_heights.append(0.2)
                if show_macd:
                    row_heights.append(0.2)
                
                fig = make_subplots(
                    rows=fig_rows,
                    cols=1,
                    shared_xaxes=True,
                    vertical_spacing=0.03,
                    row_heights=row_heights if row_heights else None,
                    subplot_titles=(f"{symbol} Chart",) + ("RSI",) * show_rsi + ("MACD",) * show_macd
                )
                
                # Main chart
                if chart_type == "Candlestick":
                    fig.add_trace(
                        go.Candlestick(
                            x=data.index,
                            open=data['Open'],
                            high=data['High'],
                            low=data['Low'],
                            close=data['Close'],
                            name=symbol
                        ),
                        row=1, col=1
                    )
                elif chart_type == "Line":
                    fig.add_trace(
                        go.Scatter(
                            x=data.index,
                            y=data['Close'],
                            mode='lines',
                            name=symbol,
                            line=dict(color='#1f77b4', width=2)
                        ),
                        row=1, col=1
                    )
                
                # Add indicators
                if show_sma:
                    fig.add_trace(
                        go.Scatter(
                            x=data.index,
                            y=data['SMA'],
                            mode='lines',
                            name=f'SMA {sma_period}',
                            line=dict(color='orange', width=1.5)
                        ),
                        row=1, col=1
                    )
                
                if show_ema:
                    fig.add_trace(
                        go.Scatter(
                            x=data.index,
                            y=data['EMA'],
                            mode='lines',
                            name=f'EMA {ema_period}',
                            line=dict(color='purple', width=1.5)
                        ),
                        row=1, col=1
                    )
                
                # Volume
                fig.add_trace(
                    go.Bar(
                        x=data.index,
                        y=data['Volume'],
                        name='Volume',
                        marker_color='rgba(100, 100, 100, 0.3)',
                        yaxis='y2'
                    ),
                    row=1, col=1
                )
                
                # RSI
                current_row = 2
                if show_rsi:
                    fig.add_trace(
                        go.Scatter(
                            x=data.index,
                            y=data['RSI'],
                            mode='lines',
                            name='RSI',
                            line=dict(color='blue', width=1.5)
                        ),
                        row=current_row, col=1
                    )
                    fig.add_hline(y=70, line_dash="dash", line_color="red", row=current_row, col=1)
                    fig.add_hline(y=30, line_dash="dash", line_color="green", row=current_row, col=1)
                    current_row += 1
                
                # MACD
                if show_macd:
                    fig.add_trace(
                        go.Scatter(
                            x=data.index,
                            y=data['MACD'],
                            mode='lines',
                            name='MACD',
                            line=dict(color='blue', width=1.5)
                        ),
                        row=current_row, col=1
                    )
                    fig.add_trace(
                        go.Scatter(
                            x=data.index,
                            y=data['MACD_Signal'],
                            mode='lines',
                            name='Signal',
                            line=dict(color='red', width=1.5)
                        ),
                        row=current_row, col=1
                    )
                    fig.add_trace(
                        go.Bar(
                            x=data.index,
                            y=data['MACD_Hist'],
                            name='Histogram',
                            marker_color='gray'
                        ),
                        row=current_row, col=1
                    )
                
                # Layout
                fig.update_layout(
                    title=f"{symbol} - Technical Analysis",
                    xaxis_rangeslider_visible=False,
                    height=600 + (fig_rows - 1) * 200,
                    showlegend=True,
                    template='plotly_white'
                )
                
                fig.update_yaxes(title_text="Price", row=1, col=1)
                fig.update_yaxes(title_text="Volume", showticklabels=False, row=1, col=1, secondary_y=True)
                
                st.plotly_chart(fig, use_container_width=True)
                
                # Statistics
                col1, col2, col3, col4, col5 = st.columns(5)
                with col1:
                    st.metric("Current", f"${data['Close'].iloc[-1]:.2f}")
                with col2:
                    change = ((data['Close'].iloc[-1] - data['Close'].iloc[-2]) / data['Close'].iloc[-2] * 100)
                    st.metric("Change", f"{change:+.2f}%")
                with col3:
                    st.metric("High", f"${data['High'].max():.2f}")
                with col4:
                    st.metric("Low", f"${data['Low'].min():.2f}")
                with col5:
                    st.metric("Volume", f"{data['Volume'].iloc[-1]:,.0f}")
                
            except Exception as e:
                st.error(f"Error loading chart: {str(e)}")
