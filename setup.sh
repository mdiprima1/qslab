#!/bin/bash
# QSL Foundation I — Research Lab Setup
# Run this once after cloning the repo.

set -e

echo ""
echo "  QSL Research Lab — Setup"
echo "  ========================"
echo ""

# Check Python version
PYTHON_CMD=""
if command -v python3 &> /dev/null; then
    PYTHON_CMD="python3"
elif command -v python &> /dev/null; then
    PYTHON_CMD="python"
else
    echo "  ERROR: Python not found."
    echo "  Please install Python 3.10 or later from python.org"
    exit 1
fi

PYTHON_VERSION=$($PYTHON_CMD --version 2>&1 | awk '{print $2}')
echo "  Found Python $PYTHON_VERSION"

# Install dependencies
echo ""
echo "  Installing packages..."
$PYTHON_CMD -m pip install --upgrade pip --quiet
$PYTHON_CMD -m pip install -r <(cat << 'REQS'
pandas>=2.0
plotly>=5.18
yfinance>=0.2.36
scipy>=1.11
pandas-ta>=0.3.14
REQS
) --quiet

echo ""
echo "  Checking sample data..."
if [ -f "data/sample/spy_daily_2000_2024.csv" ]; then
    echo "  SPY sample data found."
else
    echo "  Downloading SPY sample data..."
    mkdir -p data/sample
    $PYTHON_CMD -c "
import yfinance as yf
df = yf.download('SPY', start='2000-01-01', end='2024-12-31', auto_adjust=True, progress=False)
if hasattr(df.columns, 'droplevel'):
    try: df.columns = df.columns.droplevel(1)
    except: pass
df.to_csv('data/sample/spy_daily_2000_2024.csv')
print(f'  Saved {len(df)} rows.')
"
fi

echo ""
echo "  Setup complete."
echo ""
echo "  Next steps:"
echo "    1. Type 'claude' to start your AI tutor"
echo "    2. Type '/project:hello' for a guided welcome"
echo "    3. Or explore research/examples/01-spy-buy-hold/"
echo ""
