# Setup Guide

## Prerequisites

- Python 3.8+
- Virtual environment (recommended)
- Internet connection for market data

## Installation

### 1. Clone Repository
```bash
git clone <repository-url>
cd tradingapp
```

### 2. Create Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Optional: Install TA-Lib
```bash
# macOS
brew install ta-lib
pip install TA-Lib

# Ubuntu/Debian
sudo apt-get install libta-lib-dev
pip install TA-Lib

# Windows
# Download from: https://www.lfd.uci.edu/~gohlke/pythonlibs/#ta-lib
pip install TA_Lib-0.4.XX-cpXX-cpXXm-win_amd64.whl
```

## Configuration

### Environment Variables
Create `.env` file:
```bash
# Broker API Keys (optional)
ZERODHA_API_KEY=your_api_key
ZERODHA_API_SECRET=your_api_secret
ICICI_API_KEY=your_api_key

# SSL Certificate (optional)
USE_ZSCALER_CERT=false
```

### SSL Certificate Setup
See [SSL Configuration](ssl.md) for Zscaler certificate setup.

## Verification

Test installation:
```bash
python test_cert.py
python -c "import complete_trading_model; print('✓ Setup complete')"
```
