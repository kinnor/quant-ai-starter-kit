# ⚡ Quant AI Python Starter Kit — Quantum Gaze Inc.

![License](https://img.shields.io/badge/license-MIT-green.svg)
![Python](https://img.shields.io/badge/python-3.10%20%7C%203.11%20%7C%203.12-blue.svg)
![Channel](https://img.shields.io/badge/YouTube-Quantum%20Gaze%20Inc.-red.svg)

Welcome to the **Free Quant AI Python Starter Kit** produced by **Quantum Gaze Software Inc.**!

This production-structured repository provides a complete, modular quantitative trading system featuring real-time market data ingestion, live trade signal generation with entry/stop-loss/take-profit targets, statistical arbitrage pairs trading, multi-asset scanning, paper trading ledger, Sharpe Ratio risk engine, backtesting performance analytics, and dark-mode chart visualization.

> **Data honesty note:** the signal bot fetches real market data via yfinance. If live data cannot be fetched (offline, rate-limited), it falls back to clearly labelled **SIMULATED** demo data — every signal carries a `data_source` field (`LIVE (yfinance)` or `SIMULATED (market data unavailable)`) in both the console output and `live_signals.json`. Simulated output is for demonstrating the pipeline only and must never be treated as market data. This is an educational starter kit, not financial advice.

---

## 📂 Repository Architecture & Included Bots

```text
quant-ai-starter-kit/
│
├── dashboard.py               # Interactive Dark-Mode Web Dashboard (Streamlit UI with Live Charts & Signals)
├── notifiers.py               # Real-Time Discord & Telegram Webhook Alert Dispatcher
├── live_stock_signal_bot.py   # Live Real-Time Stock Signal Bot (Entry, Stop-Loss, Take-Profit & R:R Ratios)
├── mean_reversion_pairs_bot.py# Statistical Arbitrage & Pairs Trading Bot (Z-Score Divergence Strategy)
├── quant_bot.py               # Autonomous AI Trading Bot (Data Ingestion, Signals & Position Sizing)
├── multi_asset_scanner.py     # Multi-Asset Watchlist Scanner (Stocks, Crypto, ETFs Ranked by Momentum)
├── paper_trader.py            # Interactive Paper Trading Account Ledger & Portfolio JSON Manager
├── risk_manager.py            # Value-at-Risk (VaR 95%), CVaR & Markowitz Weight Optimization
├── backtester.py              # Strategy Backtest Engine (CAGR, Sharpe Ratio, Max Drawdown, Win Rate)
├── visualizer.py              # Dark-Mode Equity Curve & Performance Chart Generator
└── README.md                  # Documentation & Quick-Start Guide
```

---

## ⚡ Quick Start Guide (Run in 3 Minutes)

### 1. Clone & Install Dependencies
```bash
git clone https://github.com/kinnor/quant-ai-starter-kit.git
cd quant-ai-starter-kit
pip install pandas numpy yfinance matplotlib streamlit
```

### 2. Launch Interactive Web Dashboard
```bash
streamlit run dashboard.py
```

### 2. Run Live Stock Signals (Entry, Stop-Loss & Take-Profit)
```bash
python live_stock_signal_bot.py
```

### 3. Run Statistical Arbitrage Pairs Trading Bot (NVDA vs AMD)
```bash
python mean_reversion_pairs_bot.py
```

### 4. Scan Watchlist Assets (Stocks, Crypto, ETFs)
```bash
python multi_asset_scanner.py
```

### 5. Run the Autonomous Quant AI Bot
```bash
python quant_bot.py
```

### 6. Execute Simulated Paper Trades
```bash
python paper_trader.py
```

### 7. Run Historical Backtest & Analytics
```bash
python backtester.py
```

### 8. Generate Performance Equity Curve Charts
```bash
python visualizer.py
```

---

## 📐 Included Quantitative Architecture

### 1. Dynamic Stop-Loss & Take-Profit Targets
Calculates risk-adjusted execution targets based on volatility ($1:2$ Risk-to-Reward ratio):
$$\text{Stop Loss} = P_{\text{entry}} - (P_{\text{entry}} \times \text{Risk \%})$$
$$\text{Take Profit} = P_{\text{entry}} + (\text{Stop Distance} \times \text{RR Ratio})$$

### 2. Statistical Arbitrage Z-Score Spread ($Z$)
Measures pair price ratio divergence from moving average to trigger mean-reversion entries:
$$Z = \frac{\text{Ratio}_{AB} - \mu_{\text{Ratio}}}{\sigma_{\text{Ratio}}}$$

### 3. Sharpe Ratio Risk Engine ($SR$)
Calculates annualized risk-adjusted returns to filter trades with high volatility decay:
$$\text{Sharpe Ratio} = \frac{E[R_p - R_f]}{\sigma_p} \times \sqrt{252}$$

---

## 📊 Sample Live Signal Bot Output

```text
======================================================================
🚨 QUANT GAZE INC. — LIVE STOCK TRADE SIGNALS
======================================================================
📌 [NVDA] Action: BUY / LONG (HIGH)
   • Current Price: $124.50
   • Stop-Loss    : $122.01
   • Take-Profit  : $129.48
   • Risk:Reward  : 1:2.0
----------------------------------------------------------------------
📌 [AAPL] Action: BUY / LONG (HIGH)
   • Current Price: $150.20
   • Stop-Loss    : $147.20
   • Take-Profit  : $156.20
   • Risk:Reward  : 1:2.0
======================================================================
```

---

## 🏢 Corporate Info & Community

- 🏢 **Produced by**: **Quantum Gaze Software Inc.**
- 📺 **Official YouTube Channel**: [Quantum Gaze Inc. on YouTube](https://www.youtube.com/@QuantumGazeInc)
- 🌐 **Official Website**: Quantum Gaze Software Inc.

---

## 📄 License
This starter kit is released under the **MIT License** — see [LICENSE](LICENSE). Feel free to use, modify, and build upon it! Educational software only: nothing in this repository is investment advice, and no strategy performance is claimed.

**TLS note:** certificate verification is ON by default. Only on locked-down corporate networks that intercept TLS, set `QUANT_AI_INSECURE_SSL=1` (at your own risk).
