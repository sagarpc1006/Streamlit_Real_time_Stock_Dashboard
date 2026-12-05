# Live Stock Dashboard

A Streamlit dashboard for viewing recent stock prices and trading volume with data from Yahoo Finance.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Use the dashboard

1. Enter a ticker symbol in the sidebar, such as `AAPL` or `MSFT`.
2. Select a chart interval and matching history period. Available choices depend on the interval.
3. Choose how often the dashboard refreshes: every 15, 30, 60, or 120 seconds.
4. Review the latest price, change since the prior bar, latest bar volume, and last checked time above the price chart.

Data is provided by Yahoo Finance. Intraday quotes may be delayed, and the dashboard can only refresh as quickly as new data is available.

## Live Demo

Link : https://sagar-yadav-real-time-stock-dashboard.streamlit.app/
