"""
Quant AI Starter Kit — Interactive Dark-Mode Trading Dashboard
Run via: streamlit run dashboard.py
Part of Quantum Gaze Software Inc. Quant AI Suite
"""

import sys
import os
import json
import pandas as pd
import numpy as np
from datetime import datetime, timedelta

try:
    import streamlit as st
    import yfinance as yf
    import matplotlib.pyplot as plt
except ImportError:
    st = None

# Ensure local imports
sys.path.append(os.path.dirname(__file__))
from notifiers import AlertDispatcher

def calculate_technical_indicators(df: pd.DataFrame) -> pd.DataFrame:
    """Calculates SMA, Bollinger Bands, and RSI on historical pricing data."""
    df['SMA_20'] = df['Close'].rolling(window=20).mean()
    df['SMA_50'] = df['Close'].rolling(window=50).mean()
    df['STD_20'] = df['Close'].rolling(window=20).std()
    df['Upper_Band'] = df['SMA_20'] + (df['STD_20'] * 2)
    df['Lower_Band'] = df['SMA_20'] - (df['STD_20'] * 2)

    # RSI 14
    delta = df['Close'].diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
    rs = gain / loss
    df['RSI_14'] = 100 - (100 / (1 + rs))
    return df

def run_dashboard():
    if st is None:
        print("Streamlit not installed. Install via: pip install streamlit")
        return

    st.set_page_config(
        page_title="Quant AI Dashboard — Quantum Gaze Inc.",
        page_icon="⚡",
        layout="wide",
        initial_sidebar_state="expanded"
    )

    # Custom Dark Mode Styling
    st.markdown("""
        <style>
        .main { background-color: #0e1117; color: #ffffff; }
        .stMetric { background-color: #1a1c24; padding: 15px; border-radius: 8px; border: 1px solid #2d3139; }
        </style>
    """, unsafe_allow_html=True)

    # Sidebar Controls
    st.sidebar.title("⚡ Quant AI Controls")
    st.sidebar.markdown("**Quantum Gaze Software Inc.**")
    
    ticker = st.sidebar.text_input("Asset Ticker", value="NVDA").upper()
    timeframe = st.sidebar.selectbox("History Period", ["1mo", "3mo", "6mo", "1y", "2y"], index=3)
    
    st.sidebar.markdown("---")
    st.sidebar.subheader("Risk Parameters")
    risk_pct = st.sidebar.slider("Stop Loss Risk %", min_value=1.0, max_value=8.0, value=3.0, step=0.5)
    rr_ratio = st.sidebar.slider("Risk-to-Reward Ratio", min_value=1.5, max_value=4.0, value=2.0, step=0.5)

    # Header
    st.title(f"📊 Quantitative Intelligence: {ticker}")
    st.caption("Technical-analysis study dashboard: volatility bands, RSI and risk/reward geometry on live yfinance data.")
    st.caption("Educational software demo by Quantum Gaze Software Inc. — not investment advice; no performance claims. If live data cannot be loaded, the dashboard shows an error instead of synthetic data.")

    try:
        data = yf.download(ticker, period=timeframe, progress=False)
        if data.empty:
            st.error(f"Could not load data for {ticker}. Check the ticker symbol.")
            return

        if isinstance(data.columns, pd.MultiIndex):
            data.columns = data.columns.get_level_values(0)

        df = calculate_technical_indicators(data)
        current_price = float(df['Close'].iloc[-1])
        prev_price = float(df['Close'].iloc[-2])
        change_pct = ((current_price - prev_price) / prev_price) * 100
        current_rsi = float(df['RSI_14'].iloc[-1]) if not np.isnan(df['RSI_14'].iloc[-1]) else 50.0

        # Signal Logic
        stop_loss = current_price * (1 - (risk_pct / 100.0))
        stop_dist = current_price - stop_loss
        take_profit = current_price + (stop_dist * rr_ratio)

        action = "BUY" if current_rsi < 40 else "SELL" if current_rsi > 70 else "HOLD / NEUTRAL"
        signal_color = "green" if action == "BUY" else "red" if action == "SELL" else "gray"

        # Top KPI Metrics
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Current Price", f"${current_price:,.2f}", f"{change_pct:+.2f}%")
        col2.metric("RSI (14)", f"{current_rsi:.1f}", "Oversold" if current_rsi < 30 else "Overbought" if current_rsi > 70 else "Neutral")
        col3.metric("Target Entry Signal", action)
        col4.metric("Calculated Target (TP)", f"${take_profit:,.2f}", f"Stop: ${stop_loss:,.2f}")

        st.markdown("---")

        # Main Charts
        st.subheader("Price Action & Volatility Bands")
        st.line_chart(df[['Close', 'SMA_20', 'Upper_Band', 'Lower_Band']].dropna())

        # Live Signal Broadcast Section
        st.markdown("---")
        st.subheader("🚀 Live Webhook Signal Broadcast")
        
        discord_url = st.text_input("Discord Webhook URL (Optional for instant alert dispatch)", type="password")
        if st.button("Broadcast Real-Time Signal to Discord / Telegram"):
            signal_payload = {
                "ticker": ticker,
                "action": action,
                "price": current_price,
                "stop_loss": stop_loss,
                "take_profit": take_profit,
                "risk_reward_ratio": f"1:{rr_ratio}",
                "strategy": "Mean Reversion + Volatility Band Engine"
            }
            dispatcher = AlertDispatcher(discord_webhook_url=discord_url if discord_url else None)
            if discord_url:
                sent = dispatcher.send_discord_alert(signal_payload)
                if sent:
                    st.success(f"Signal alert for {ticker} successfully broadcast to Discord!")
                else:
                    st.warning("Webhook dispatch failed. Verify URL.")
            else:
                st.info(f"Signal generated: {json.dumps(signal_payload, indent=2)}")

    except Exception as e:
        st.error(f"Error executing quantitative pipeline: {e}")

if __name__ == "__main__":
    run_dashboard()
