# 🚀 Trading System Setup Guide

## Step-by-Step Installation and Configuration

### Prerequisites
- Python 3.8 or higher
- macOS/Linux/Windows
- Internet connection
- Broker account (Zerodha/ICICI)

---

## 📦 Step 1: System Dependencies

### macOS
```bash
# Install Homebrew (if not installed)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install TA-Lib
brew install ta-lib
```

### Ubuntu/Debian
```bash
sudo apt-get update
sudo apt-get install libta-lib-dev
```

### Windows
```bash
# Download TA-Lib from: https://www.lfd.uci.edu/~gohlke/pythonlibs/#ta-lib
# Install using pip install downloaded_file.whl
```

---

## 🐍 Step 2: Python Environment

```bash
# Navigate to trading system folder
cd trading_system

# Create virtual environment (recommended)
python -m venv trading_env
source trading_env/bin/activate  # On Windows: trading_env\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

---

## 🔑 Step 3: Broker API Setup

### Option A: Zerodha Kite API

1. **Register for API Access**
   - Visit: https://kite.trade/
   - Click "Get Started"
   - Complete KYC verification
   - Pay ₹2000 setup fee

2. **Get API Credentials**
   - Login to Kite Connect dashboard
   - Create new app
   - Note down API Key and API Secret

3. **Set Environment Variables**
   ```bash
   # Add to ~/.bashrc or ~/.zshrc
   export ZERODHA_API_KEY="your_api_key_here"
   export ZERODHA_API_SECRET="your_api_secret_here"
   
   # Reload shell
   source ~/.bashrc
   ```

### Option B: ICICI Direct API

1. **Apply for API Access**
   - Visit ICICI Direct website
   - Contact customer support for API access
   - Complete documentation

2. **Set Environment Variables**
   ```bash
   export ICICI_API_KEY="your_api_key"
   export ICICI_USER_ID="your_user_id"
   export ICICI_PASSWORD="your_password"
   ```

---

## 🧪 Step 4: Test Installation

### Basic Test
```bash
python -c "
import pandas as pd
import numpy as np
import talib
import xgboost
print('✅ All dependencies installed successfully!')
"
```

### Model Test
```bash
python -c "
from complete_trading_model import CompleteTradingModel
model = CompleteTradingModel()
print('✅ Trading model imported successfully!')
"
```

---

## 🎯 Step 5: First Run

### 1. Train Your First Model
```python
# Create file: test_model.py
from complete_trading_model import CompleteTradingModel

# Initialize model
model = CompleteTradingModel()

# Train on Reliance stock (2 years of data)
print("Training model on RELIANCE...")
model.train('RELIANCE.NS')  # .NS for NSE stocks

# Generate signal
print("Generating signal...")
signal = model.generate_signal('RELIANCE.NS')

print(f"Signal: {signal['signal']}")
print(f"Confidence: {signal['confidence']:.2f}")
print(f"Expected Return: {signal['predicted_return']:.4f}")
```

### 2. Run the Test
```bash
python test_model.py
```

---

## 🔄 Step 6: Broker Integration

### Zerodha Authentication Flow

1. **Get Login URL**
   ```python
   from broker_integration import ZerodhaBroker
   
   broker = ZerodhaBroker(
       api_key="your_api_key",
       api_secret="your_api_secret"
   )
   
   print("Login URL:", broker.get_login_url())
   ```

2. **Manual Login**
   - Open the URL in browser
   - Login with Zerodha credentials
   - Copy `request_token` from redirect URL

3. **Generate Session**
   ```python
   # Use request_token from step 2
   access_token = broker.generate_session("request_token_here")
   print("Access Token:", access_token)
   ```

### Test Broker Connection
```python
# Test portfolio access
holdings = broker.get_holdings()
print("Holdings:", holdings)

# Test quote
quote = broker.get_quote("RELIANCE")
print("RELIANCE Quote:", quote)
```

---

## 🤖 Step 7: Automated Trading

### Create Auto Trading Script
```python
# Create file: auto_trader.py
from complete_trading_model import CompleteTradingModel
from broker_integration import ZerodhaBroker, AutoTrader

# Setup
model = CompleteTradingModel()
model.train('RELIANCE.NS')

broker = ZerodhaBroker(
    api_key="your_api_key",
    api_secret="your_api_secret",
    access_token="your_access_token"
)

# Create auto trader
auto_trader = AutoTrader(model, broker)

# Run strategy
symbols = ['RELIANCE', 'TCS', 'INFY']
results = auto_trader.run_strategy(symbols)

for result in results:
    print(f"{result['symbol']}: {result.get('signal', 'ERROR')}")
```

---

## ⚠️ Step 8: Safety Measures

### Paper Trading First
```python
# Modify broker_integration.py for paper trading
class PaperTradingBroker:
    def __init__(self):
        self.portfolio = {'cash': 100000, 'positions': {}}
    
    def place_order(self, symbol, quantity, transaction_type="BUY"):
        # Simulate order without real execution
        print(f"PAPER TRADE: {transaction_type} {quantity} {symbol}")
        return {"status": "success", "order_id": "PAPER123"}
```

### Risk Limits
```python
# Set conservative limits for live trading
model = CompleteTradingModel(
    initial_capital=10000,    # Start small
    max_position=0.02,        # Max 2% per position
    stop_loss=0.02           # 2% stop loss
)
```

---

## 📊 Step 9: Monitoring and Logging

### Create Logging System
```python
# Create file: trading_logger.py
import logging
from datetime import datetime

logging.basicConfig(
    filename=f'trading_log_{datetime.now().strftime("%Y%m%d")}.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def log_trade(symbol, signal, confidence, execution_result):
    logging.info(f"Symbol: {symbol}, Signal: {signal}, "
                f"Confidence: {confidence}, Result: {execution_result}")
```

---

## 🔧 Troubleshooting

### Common Issues and Solutions

1. **Import Error: No module named 'talib'**
   ```bash
   # Reinstall TA-Lib
   pip uninstall TA-Lib
   pip install TA-Lib
   ```

2. **Zerodha API Error: Invalid API Key**
   - Verify API key in Kite Connect dashboard
   - Check environment variables
   - Ensure API is activated

3. **Data Download Error**
   ```python
   # Use different data source
   import yfinance as yf
   data = yf.download('RELIANCE.NS', period='1y')
   ```

4. **Memory Error During Training**
   ```python
   # Reduce data size
   model.train('RELIANCE.NS', period='6mo')  # Use 6 months instead of 2 years
   ```

---

## 📈 Next Steps

1. **Start with Paper Trading**: Test thoroughly before live trading
2. **Monitor Performance**: Track model accuracy and returns
3. **Gradual Scaling**: Increase position sizes gradually
4. **Regular Retraining**: Retrain models monthly
5. **Risk Management**: Always use stop losses and position limits

---

## 📞 Support Checklist

Before seeking help, ensure:
- [ ] All dependencies installed correctly
- [ ] Environment variables set
- [ ] Broker API credentials valid
- [ ] Internet connection stable
- [ ] Tested with paper trading first

**Remember**: Start small, test thoroughly, and never risk more than you can afford to lose!
