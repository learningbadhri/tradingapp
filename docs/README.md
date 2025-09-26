# Documentation Index

## Getting Started
- [Setup Guide](setup.md) - Installation and configuration
- [Usage Guide](usage.md) - How to use the system

## Technical Documentation
- [API Documentation](api.md) - Broker APIs and trading model
- [SSL Configuration](ssl.md) - Certificate setup for corporate networks

## Quick Links

### Installation
```bash
git clone <repo>
cd tradingapp
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### Run Application
```bash
streamlit run dashboard_simple.py
```

### SSL Certificate (if needed)
```bash
export USE_ZSCALER_CERT=true
```

## File Structure
```
docs/
├── README.md      # This file
├── setup.md       # Installation guide
├── usage.md       # Usage examples
├── api.md         # API documentation
└── ssl.md         # SSL certificate setup
```
