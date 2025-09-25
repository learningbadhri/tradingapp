# Trading System Dashboard - Setup & Troubleshooting Guide

## Quick Start

### 1. Setup Virtual Environment
```bash
cd /Users/badhrinath.srinivasan/trading_system
python3 -m venv venv
source venv/bin/activate
```

### 2. Install Dependencies
```bash
pip install -r requirements_simple.txt
```

### 3. Run Dashboard
```bash
streamlit run dashboard_simple.py
```

Dashboard will open at: `http://localhost:8501`

## Alternative Run Methods

### Method 1: Using Launcher Script
```bash
python run_dashboard.py
```

### Method 2: Direct Streamlit
```bash
source venv/bin/activate
streamlit run dashboard_simple.py --server.port 8501
```

### Method 3: Background Process
```bash
nohup streamlit run dashboard_simple.py &
```

## Configuration Status Check

### ICICI API Configuration
Your credentials are stored in `.env`:
- ✅ ICICI_API_KEY: N4KDf176Q535S5F73738_C5425v79062
- ✅ ICICI_API_SECRET: 78I59N09U68175x93730DP5G$7VeE194
- ✅ ICICI_USER_ID: WT032015
- ✅ ICICI_PASSWORD: 814B@dhri

### Verify Configuration
```bash
python -c "from broker_config import BrokerConfig; c=BrokerConfig(); print('API Key:', bool(c.ICICI_API_KEY))"
```

## Dashboard Features

### 1. Market Overview
- Quick market check for Indian indices
- Real-time market monitoring
- Sector performance overview

### 2. Sector Analysis
- Visual sector heatmap
- Performance comparison
- Sector rotation analysis

### 3. Simple Signals
- Basic buy/sell signals
- Moving average analysis
- Price trend indicators

### 4. Portfolio Monitor
- ICICI configuration status
- Sample portfolio display
- P&L tracking

## Troubleshooting

### Issue 1: ModuleNotFoundError
**Error:** `No module named 'talib'` or `No module named 'xgboost'`

**Solution:**
```bash
# Use simplified dashboard instead
streamlit run dashboard_simple.py
```

### Issue 2: Virtual Environment Issues
**Error:** `pip: command not found` or `externally-managed-environment`

**Solution:**
```bash
# Recreate virtual environment
rm -rf venv
python3 -m venv venv
source venv/bin/activate
pip install -r requirements_simple.txt
```

### Issue 3: Port Already in Use
**Error:** `Port 8501 is already in use`

**Solution:**
```bash
# Use different port
streamlit run dashboard_simple.py --server.port 8502
```

### Issue 4: Import Errors
**Error:** `cannot import name 'QuickMarketCheck'`

**Solution:**
- Use `dashboard_simple.py` instead of `dashboard.py`
- Check file exists: `ls -la *.py`

### Issue 5: Network/Data Issues
**Error:** `Error fetching data` or `Connection timeout`

**Solution:**
```bash
# Test internet connection
ping google.com

# Test yfinance
python -c "import yfinance as yf; print(yf.Ticker('AAPL').info['regularMarketPrice'])"
```

### Issue 6: Permission Denied
**Error:** `Permission denied` when running scripts

**Solution:**
```bash
chmod +x *.py
chmod +x run_dashboard.py
```

## Environment Variables Setup

### Option 1: Using .env file (Current)
File already exists with your credentials

### Option 2: Shell exports
```bash
export ICICI_API_KEY="N4KDf176Q535S5F73738_C5425v79062"
export ICICI_API_SECRET="78I59N09U68175x93730DP5G$7VeE194"
export ICICI_USER_ID="WT032015"
export ICICI_PASSWORD="814B@dhri"
```

### Option 3: Add to shell profile
```bash
echo 'export ICICI_API_KEY="N4KDf176Q535S5F73738_C5425v79062"' >> ~/.zshrc
source ~/.zshrc
```

## Testing Individual Components

### Test Market Check
```bash
python quick_market_check.py
```

### Test Sector Heatmap
```bash
python sector_heatmap.py
```

### Test Market Monitor
```bash
python -c "from market_monitor import MarketMonitor; m=MarketMonitor(); m.display_market_status()"
```

### Test Configuration
```bash
python -c "from broker_config import BrokerConfig; print(BrokerConfig())"
```

## Performance Optimization

### Reduce Memory Usage
```bash
# Set environment variable
export STREAMLIT_SERVER_MAX_UPLOAD_SIZE=50
```

### Cache Data
Add to dashboard:
```python
@st.cache_data(ttl=300)  # Cache for 5 minutes
def get_market_data():
    # Your data fetching code
```

## Security Notes

1. **API Keys**: Stored in `.env` file (not in git)
2. **Permissions**: Dashboard runs on localhost only
3. **Data**: No sensitive data logged to console

## Common Commands

### Start Dashboard
```bash
cd /Users/badhrinath.srinivasan/trading_system
source venv/bin/activate
streamlit run dashboard_simple.py
```

### Stop Dashboard
- Press `Ctrl+C` in terminal
- Or close browser tab

### Update Dependencies
```bash
pip install --upgrade streamlit plotly yfinance
```

### Check Logs
```bash
# Streamlit logs
tail -f ~/.streamlit/logs/streamlit.log

# Or run with verbose output
streamlit run dashboard_simple.py --logger.level debug
```

## File Structure
```
trading_system/
├── dashboard_simple.py      # Main dashboard (recommended)
├── dashboard.py            # Full dashboard (needs talib)
├── run_dashboard.py        # Launcher script
├── .env                    # API credentials
├── requirements_simple.txt # Dependencies
├── quick_market_check.py   # Market analysis
├── sector_heatmap.py      # Sector visualization
├── market_monitor.py      # Real-time monitoring
├── broker_config.py       # Configuration
└── venv/                  # Virtual environment
```

## Support

If issues persist:
1. Check Python version: `python --version` (should be 3.8+)
2. Check pip version: `pip --version`
3. Recreate virtual environment
4. Use `dashboard_simple.py` for basic functionality

## Success Indicators

✅ Virtual environment activated
✅ Dependencies installed
✅ Dashboard opens in browser
✅ Market data loads
✅ ICICI config shows as configured
✅ No error messages in terminal
