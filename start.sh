#!/bin/bash
# Quick start script for Trading System Dashboard

echo "🚀 Starting Trading System Dashboard..."
echo "=================================="

# Check if we're in the right directory
if [ ! -f "dashboard_simple.py" ]; then
    echo "❌ Error: dashboard_simple.py not found"
    echo "Please run this script from the trading_system directory"
    exit 1
fi

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Check if requirements are installed
if ! pip show streamlit > /dev/null 2>&1; then
    echo "📥 Installing dependencies..."
    pip install -r requirements_simple.txt
fi

# Check configuration
echo "⚙️  Checking ICICI configuration..."
python -c "
from broker_config import BrokerConfig
c = BrokerConfig()
print('✅ API Key configured' if c.ICICI_API_KEY else '❌ API Key missing')
print('✅ API Secret configured' if c.ICICI_API_SECRET else '❌ API Secret missing')
print('✅ User ID configured' if c.ICICI_USER_ID else '❌ User ID missing')
print('✅ Password configured' if c.ICICI_PASSWORD else '❌ Password missing')
"

echo ""
echo "🌐 Starting dashboard on http://localhost:8501"
echo "Press Ctrl+C to stop"
echo ""

# Start the dashboard
streamlit run dashboard_simple.py
