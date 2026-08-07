"""
===============================================================================
QUANT GAZE INC. — QUANT AI VISUALIZER ENGINE
===============================================================================
Generates high-resolution performance plots, equity curves, and signal charts.

Produced by Quantum Gaze Software Inc.
===============================================================================
"""

import sys
import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

def plot_equity_curve(df: pd.DataFrame, output_image_path: str = "quant_performance.png"):
    """Renders dark-mode quantitative performance equity curve chart."""
    plt.style.use('dark_background')
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8), gridspec_kw={'height_ratios': [3, 1]}, sharex=True)
    
    # Equity Curve
    ax1.plot(df.index, df['Strategy_Equity'], label='Quant AI Strategy', color='#10B981', linewidth=2)
    ax1.plot(df.index, df['Benchmark_Equity'], label='Benchmark (SPY)', color='#6366F1', linestyle='--', linewidth=1.5)
    ax1.set_title("QUANT GAZE INC. — AI STRATEGY vs BENCHMARK EQUITY CURVE", fontsize=14, fontweight='bold', pad=15, color='#F3F4F6')
    ax1.set_ylabel("Portfolio Value ($)", fontsize=11)
    ax1.grid(True, linestyle=':', alpha=0.3)
    ax1.legend(loc='upper left', frameon=True, facecolor='#1F2937')

    # Drawdown Chart
    rolling_max = df['Strategy_Equity'].cummax()
    drawdown = (df['Strategy_Equity'] - rolling_max) / rolling_max
    ax2.fill_between(df.index, drawdown * 100, 0, color='#EF4444', alpha=0.5, label='Drawdown (%)')
    ax2.set_ylabel("Drawdown (%)", fontsize=11)
    ax2.grid(True, linestyle=':', alpha=0.3)
    ax2.legend(loc='lower left', frameon=True, facecolor='#1F2937')

    plt.tight_layout()
    plt.savefig(output_image_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"[✓] Performance plot saved to: {output_image_path}")

if __name__ == "__main__":
    from backtester import QuantBacktester
    bt = QuantBacktester()
    df = bt.fetch_data()
    df['Signal'] = np.where((df['SMA_20'] > df['SMA_50']) & (df['Momentum'] > 0.3), 1, 0)
    df['Strategy_Returns'] = df['Signal'].shift(1) * df['Returns']
    df['Benchmark_Equity'] = 10000.0 * (1 + df['Returns']).cumprod()
    df['Strategy_Equity'] = 10000.0 * (1 + df['Strategy_Returns']).cumprod()
    plot_equity_curve(df)
