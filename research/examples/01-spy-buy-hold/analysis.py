"""
SPY Buy-and-Hold Benchmark Analysis
QSL Foundation I — Example Research Project

This script establishes the SPY benchmark that every strategy
in the course is measured against.

Run this script to see what buy-and-hold delivers and what it costs.
"""

import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from pathlib import Path
import sys

# Add project root to path so we can import shared/
sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent.parent))

from shared.data import load_sample, validate, split_is_oos
from shared.metrics import cagr, max_drawdown, sharpe_ratio, sortino_ratio, calmar_ratio

# --- QSL Plotly Theme ---
QSL_BG = '#0a0e17'
QSL_TEXT = '#e2e4e9'
QSL_GRID = 'rgba(255,255,255,0.06)'
QSL_COLORS = ['#2563EB', '#60A5FA', '#34D399', '#F59E0B',
              '#EF4444', '#A78BFA', '#F97316', '#EC4899']
QSL_FONT = 'Inter'


def qsl_layout(fig, title):
    """Apply the QSL dark theme to a Plotly figure."""
    fig.update_layout(
        title=dict(text=title, font=dict(family=QSL_FONT, size=18, color=QSL_TEXT)),
        paper_bgcolor=QSL_BG,
        plot_bgcolor=QSL_BG,
        font=dict(family=QSL_FONT, color=QSL_TEXT),
        xaxis=dict(gridcolor=QSL_GRID, zerolinecolor=QSL_GRID),
        yaxis=dict(gridcolor=QSL_GRID, zerolinecolor=QSL_GRID),
        legend=dict(bgcolor='rgba(0,0,0,0)'),
        margin=dict(l=60, r=30, t=60, b=40),
    )
    return fig


# --- Load and Validate Data ---
print("Loading SPY sample data...")
df = load_sample('SPY')
quality = validate(df)

print(f"Data range: {quality['date_range']}")
print(f"Rows: {quality['rows']}")
print(f"Data valid: {quality['is_valid']}")
if not quality['is_valid']:
    print(f"  Gaps: {quality['gaps']}, NaNs: {quality['nans']}, Outliers: {quality['outliers']}")

# --- Compute Returns ---
returns = df['Close'].pct_change().dropna()

# --- Full Period Metrics ---
print("\n" + "="*50)
print("SPY Buy-and-Hold: 2005-2024")
print("="*50)
print(f"  CAGR:           {cagr(returns):>8.1%}")
print(f"  Max Drawdown:   {max_drawdown(returns):>8.1%}")
print(f"  Sharpe Ratio:   {sharpe_ratio(returns):>8.3f}")
print(f"  Sortino Ratio:  {sortino_ratio(returns):>8.3f}")
print(f"  Calmar Ratio:   {calmar_ratio(returns):>8.3f}")

# --- IS/OOS Split ---
is_data, oos_data, holdout = split_is_oos(df)
is_returns = is_data['Close'].pct_change().dropna()
oos_returns = oos_data['Close'].pct_change().dropna()

print(f"\n  In-Sample (2005-2022):")
print(f"    CAGR: {cagr(is_returns):.1%}  |  Sharpe: {sharpe_ratio(is_returns):.3f}")
print(f"\n  Out-of-Sample (2023):")
print(f"    CAGR: {cagr(oos_returns):.1%}  |  Sharpe: {sharpe_ratio(oos_returns):.3f}")
print(f"\n  Holdout (2024+): LOCKED — used in Module 13 only")

# --- Equity Curve ---
equity = (1 + returns).cumprod() * 10000  # $10,000 starting capital

fig = make_subplots(rows=2, cols=1, shared_xaxes=True,
                    row_heights=[0.7, 0.3], vertical_spacing=0.05)

fig.add_trace(go.Scatter(
    x=equity.index, y=equity.values,
    name='SPY Buy-and-Hold',
    line=dict(color=QSL_COLORS[0], width=2),
), row=1, col=1)

# Drawdown
cummax = equity.cummax()
drawdown = (equity / cummax - 1) * 100

fig.add_trace(go.Scatter(
    x=drawdown.index, y=drawdown.values,
    name='Drawdown',
    fill='tozeroy',
    line=dict(color=QSL_COLORS[4], width=1),
    fillcolor='rgba(239, 68, 68, 0.3)',
), row=2, col=1)

fig.update_yaxes(title_text='Portfolio Value ($)', row=1, col=1)
fig.update_yaxes(title_text='Drawdown (%)', row=2, col=1)

qsl_layout(fig, 'SPY Buy-and-Hold: $10,000 Invested in 2005')
fig.update_layout(height=600, showlegend=True)

# Save chart
output_dir = Path(__file__).parent / 'charts'
output_dir.mkdir(exist_ok=True)
fig.write_html(str(output_dir / 'spy_equity_drawdown.html'))
print(f"\nChart saved to {output_dir / 'spy_equity_drawdown.html'}")

# Show in browser
fig.show()
