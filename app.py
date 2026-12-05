from datetime import datetime
import math

import streamlit as st
import yfinance as yf

st.set_page_config(page_title="Live Stock Dashboard", layout="wide")

st.title("Live Stock Dashboard")

st.sidebar.header("Market settings")
ticker_symbol = st.sidebar.text_input("Ticker symbol", "AAPL").strip().upper()
interval = st.sidebar.selectbox("Chart interval", ["1m", "5m", "15m", "1h", "1d"])

if interval == "1m":
    period_options = ["1d", "5d"]
elif interval in {"5m", "15m"}:
    period_options = ["1d", "5d", "1mo"]
elif interval == "1h":
    period_options = ["1d", "5d", "1mo", "3mo", "6mo", "1y"]
else:
    period_options = ["1mo", "6mo", "1y", "5y"]

period = st.sidebar.selectbox("History", period_options)
refresh_seconds = st.sidebar.selectbox("Refresh every", [15, 30, 60, 120], index=1)

st.caption(
    f"Yahoo Finance data refreshes every {refresh_seconds} seconds. "
    "Intraday quotes may be delayed and generally update with each chart interval."
)


@st.cache_data(ttl=10, show_spinner=False)
def load_history(symbol, history_period, history_interval):
    return yf.Ticker(symbol).history(period=history_period, interval=history_interval)


@st.fragment(run_every=refresh_seconds)
def show_live_chart(symbol, history_period, history_interval):
    st.subheader(f"{symbol} price")

    try:
        history = load_history(symbol, history_period, history_interval)
    except Exception as error:
        st.error(f"Unable to load price data for {symbol}: {error}")
        return

    if history.empty or "Close" not in history:
        st.warning("No price data returned. Check the ticker symbol or try another interval.")
        return

    history = history.dropna(subset=["Close"])
    if history.empty:
        st.warning("No usable price data returned for this selection.")
        return

    latest_price = float(history["Close"].iloc[-1])
    delta = None
    if len(history) > 1:
        previous_price = float(history["Close"].iloc[-2])
        change = latest_price - previous_price
        change_percent = change / previous_price * 100 if previous_price else 0
        delta = f"{change:+.2f} ({change_percent:+.2f}%) since prior bar"

    price_column, volume_column, checked_column = st.columns(3)
    price_column.metric("Latest price", f"{latest_price:,.2f}", delta=delta)
    if "Volume" in history and not history["Volume"].empty:
        latest_volume = history["Volume"].iloc[-1]
        try:
            volume_text = f"{int(latest_volume):,}" if math.isfinite(float(latest_volume)) else "N/A"
        except (TypeError, ValueError, OverflowError):
            volume_text = "N/A"
        volume_column.metric("Latest bar volume", volume_text)
    checked_column.metric("Last checked", datetime.now().astimezone().strftime("%H:%M:%S %Z"))

    st.line_chart(history[["Close"]], height=420, x_label="Time", y_label="Price")


if ticker_symbol:
    show_live_chart(ticker_symbol, period, interval)
else:
    st.info("Enter a ticker symbol to view its live chart.")