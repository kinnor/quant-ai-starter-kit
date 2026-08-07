# ⚡ Quant AI Python Starter Kit — Quantum Gaze Inc.

![License](https://img.shields.io/badge/license-MIT-green.svg)
![Python](https://img.shields.io/badge/python-3.10%20%7C%203.11%20%7C%203.12-blue.svg)
![Channel](https://img.shields.io/badge/YouTube-Quantum%20Gaze%20Inc.-red.svg)

Welcome to the **Free Quant AI Python Starter Kit** produced by **Quantum Gaze Software Inc.**!

This production-structured repository provides a complete, modular quantitative trading system featuring real-time market data ingestion, multi-asset scanning, paper trading execution ledger, Sharpe Ratio risk engine, backtesting performance analytics, and dark-mode chart visualization.

---

## 📂 Repository Architecture

```text
quant-ai-starter-kit/
│
├── quant_bot.py            # Real-time AI Trading Bot (Data Ingestion, Signals & Position Sizing)
├── multi_asset_scanner.py  # Multi-Asset Watchlist Scanner (Stocks, Crypto, ETFs Ranked by Momentum)
├── paper_trader.py         # Interactive Paper Trading Account Ledger & Portfolio JSON Manager
├── risk_manager.py         # Value-at-Risk (VaR 95%), CVaR & Markowitz Weight Optimization
├── backtester.py           # Strategy Backtest Engine (CAGR, Sharpe Ratio, Max Drawdown, Win Rate)
├── visualizer.py           # Dark-Mode Equity Curve & Performance Chart Generator
└── README.md               # Documentation & Quick-Start Guide
```

---

## ⚡ Quick Start Guide (Run in 3 Minutes)

### 1. Clone & Install Dependencies
```bash
git clone https://github.com/kinnor/quant-ai-starter-kit.git
cd quant-ai-starter-kit
pip install pandas numpy yfinance matplotlib
```

### 2. Scan Watchlist Assets (Stocks, Crypto, ETFs)
```bash
python multi_asset_scanner.py
```

### 3. Run the Autonomous Quant AI Bot
```bash
python quant_bot.py
```

### 4. Execute Simulated Paper Trades
```bash
python paper_trader.py
```

### 5. Run Historical Backtest & Analytics
```bash
python backtester.py
```

### 6. Generate Performance Equity Curve Charts
```bash
python visualizer.py
```

---

## 📐 Included Quantitative Architecture

### 1. Sharpe Ratio Risk Engine ($SR$)
Calculates annualized risk-adjusted returns to filter trades with high volatility decay:
$$\text{Sharpe Ratio} = \frac{E[R_p - R_f]}{\sigma_p} \times \sqrt{252}$$

### 2. Volatility-Adjusted Momentum Scoring
Evaluates real-time price trend momentum normalized against 20-day standard deviation:
$$\text{Momentum Score} = \frac{P_{\text{close}} - \text{SMA}_{20}}{\sigma_{20} \times P_{\text{close}} + \epsilon}$$

### 3. Value-at-Risk Engine ($\text{VaR}_{95\%}$)
Calculates maximum expected drawdown at a 95% confidence interval:
$$\text{VaR}_{95\%} = \text{Percentile}(\text{Returns}, 5\%)$$

---

## 📊 Sample Multi-Asset Scanner Output

```text
======================================================================
🏆 QUANT GAZE INC. — MULTI-ASSET RANKING REPORT
======================================================================
ticker   price  sharpe_ratio  momentum_score  volatility_pct         action
 NVDA   124.50          2.45            2.85            2.10  🟢 STRONG BUY
 AAPL   150.20          2.14            2.55            1.45  🟢 STRONG BUY
  SPY   545.10          1.80            1.20            0.85  🟢 STRONG BUY
BTC-USD 64500.00        1.42            0.88            3.50     🟡 NEUTRAL
======================================================================
```

---

## 🏢 Corporate Info & Community

- 🏢 **Produced by**: **Quantum Gaze Software Inc.**
- 📺 **Official YouTube Channel**: [Quantum Gaze Inc. on YouTube](https://youtube/@QuantumGazeInc)
- 🌐 **Official Website**: Quantum Gaze Software Inc.

---

## 📄 License
This starter kit is released under the **MIT License**. Feel free to use, modify, and build upon it!
