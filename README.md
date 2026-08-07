# ⚡ Quant AI Python Starter Kit — Quantum Gaze Inc.

![License](https://img.shields.io/badge/license-MIT-green.svg)
![Python](https://img.shields.io/badge/python-3.10%20%7C%203.11%20%7C%203.12-blue.svg)
![Channel](https://img.shields.io/badge/YouTube-Quantum%20Gaze%20Inc.-red.svg)

Welcome to the **Free Quant AI Python Starter Kit** produced by **Quantum Gaze Software Inc.**!

This production-structured repository provides a complete, modular quantitative trading system featuring real-time market data ingestion, volatility-adjusted momentum scoring, Sharpe Ratio risk engine, backtesting performance analytics, and dark-mode chart visualization.

---

## 📂 Repository Architecture

```text
quant-ai-starter-kit/
│
├── quant_bot.py      # Real-time AI Trading Bot (Data Ingestion, Signals & Position Sizing)
├── backtester.py     # Strategy Backtest Engine (CAGR, Sharpe Ratio, Max Drawdown, Win Rate)
├── visualizer.py     # Dark-Mode Equity Curve & Performance Chart Generator
└── README.md         # Documentation & Quick-Start Guide
```

---

## ⚡ Quick Start Guide (Run in 3 Minutes)

### 1. Clone & Install Dependencies
```bash
git clone https://github.com/kinnor/quant-ai-starter-kit.git
cd quant-ai-starter-kit
pip install pandas numpy yfinance matplotlib
```

### 2. Run the Autonomous Quant AI Bot
```bash
python quant_bot.py
```

### 3. Run Historical Backtest & Analytics
```bash
python backtester.py
```

### 4. Generate Performance Equity Curve Charts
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

### 3. Sharpe-Sized Dynamic Position Engine
Calculates trade allocation based on portfolio risk tolerance (e.g. max 2% drawdown risk per trade):
$$\text{Position Size} = \frac{\text{Portfolio Capital} \times \text{Risk \%}}{\text{Stop Loss Distance}}$$

---

## 📊 Sample Backtest Output

```text
=================================================================
📊 BACKTEST PERFORMANCE REPORT: AAPL (1y)
=================================================================
💰 Initial Capital        : $10,000.00
🏆 Final Strategy Equity  : $12,480.00 (+24.80%)
📈 Benchmark SPY Equity   : $11,120.00 (+11.20%)
⚡ Strategy Sharpe Ratio  : 2.14
📉 Maximum Drawdown       : -4.10%
🎯 Win Rate               : 68.4%
=================================================================
```

---

## 🏢 Corporate Info & Community

- 🏢 **Produced by**: **Quantum Gaze Software Inc.**
- 📺 **Official YouTube Channel**: [Quantum Gaze Inc. on YouTube](https://youtube/@QuantumGazeInc)
- 🌐 **Official Website**: Quantum Gaze Software Inc.

---

## 📄 License
This starter kit is released under the **MIT License**. Feel free to use, modify, and build upon it!
