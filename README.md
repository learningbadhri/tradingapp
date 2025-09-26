# AI Trading System v1.0.1

A comprehensive machine learning-based trading system with broker integration for automated trading.

## 🚀 Quick Start

```bash
# Clone and setup
cd tradingapp
source venv/bin/activate

# Run dashboard
streamlit run dashboard_simple.py
```

## 📊 Features

- **ML Trading Model**: Ensemble learning with 50+ technical indicators
- **Broker Integration**: Zerodha & ICICI API support
- **Market Monitoring**: Real-time indices and sector tracking
- **Risk Management**: Kelly Criterion position sizing
- **SSL Certificate Support**: Zscaler certificate configuration

## 📁 Project Structure

```
tradingapp/
├── README.md                    # Main documentation
├── docs/                        # Detailed documentation
│   ├── setup.md                # Setup instructions
│   ├── usage.md                # Usage examples
│   ├── api.md                  # API documentation
│   └── ssl.md                  # SSL certificate setup
├── complete_trading_model.py    # Main ML trading model
├── broker_integration.py        # Broker API integration
├── market_monitor.py           # Market monitoring
├── dashboard_simple.py         # Streamlit dashboard
├── cert_config.py              # SSL certificate configuration
└── requirements.txt            # Dependencies
```

## 📚 Documentation

- [Setup Guide](docs/setup.md) - Installation and configuration
- [Usage Guide](docs/usage.md) - How to use the system
- [API Documentation](docs/api.md) - Broker API setup
- [SSL Configuration](docs/ssl.md) - Certificate setup

## ⚠️ Disclaimer

This software is for educational purposes only. Trading involves substantial risk of loss.
