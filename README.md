# AI Trading System

A comprehensive machine learning-based trading system with broker integration for automated trading.

## 📁 Project Structure

```
trading_system/
├── README.md                    # This documentation
├── requirements.txt             # Python dependencies
├── complete_trading_model.py    # Main ML trading model
├── broker_integration.py        # Zerodha & ICICI API integration
├── broker_config.py            # Configuration and setup instructions
├── trading_model.py            # Basic trading model (legacy)
├── advanced_features.py        # Advanced technical indicators
├── risk_management.py          # Risk management utilities
└── ensemble_model.py           # Ensemble learning methods
```

## 🚀 Quick Start

### Step 1: Installation
```bash
cd trading_system
pip install -r requirements.txt
```

### Step 2: Basic Usage
```python
from complete_trading_model import CompleteTradingModel

# Create and train model
model = CompleteTradingModel()
model.train('RELIANCE')  # Train on Reliance stock

# Generate trading signal
signal = model.generate_signal('RELIANCE')
print(f"Signal: {signal['signal']}")
print(f"Confidence: {signal['confidence']:.2f}")
```

## 📊 Features

### Machine Learning Model
- **Ensemble Learning**: Random Forest + XGBoost + Ridge + SVR
- **Advanced Features**: 50+ technical indicators
- **Risk Management**: Kelly Criterion position sizing
- **Backtesting**: Comprehensive performance evaluation

### Technical Indicators
- **Momentum**: MACD, RSI, Stochastic, Williams %R
- **Volatility**: Bollinger Bands, ATR
- **Volume**: OBV, A/D Line
- **Patterns**: Candlestick patterns, Support/Resistance

### Broker Integration
- **Zerodha Kite API**: Live trading integration
- **ICICI Direct API**: Alternative broker support
- **Auto Execution**: ML signals → Live trades

## 🔧 Setup Instructions

### 1. Install Dependencies
```bash
# Install TA-Lib (required for technical indicators)
# On macOS:
brew install ta-lib

# On Ubuntu/Debian:
sudo apt-get install libta-lib-dev

# Install Python packages
pip install -r requirements.txt
```

### 2. Broker API Setup

#### Zerodha Kite API
1. Visit https://kite.trade/
2. Create developer account
3. Get API credentials
4. Set environment variables:
```bash
export ZERODHA_API_KEY="your_api_key"
export ZERODHA_API_SECRET="your_api_secret"
```

#### ICICI Direct API
1. Apply for API access at ICICI Direct
2. Get credentials
3. Set environment variables:
```bash
export ICICI_API_KEY="your_api_key"
export ICICI_USER_ID="your_user_id"
export ICICI_PASSWORD="your_password"
```

## 📊 Market Monitoring

### Real-time Market Dashboard
```bash
# Comprehensive market monitor
python market_monitor.py

# Quick market check
python quick_market_check.py

# Visual sector heatmap
python sector_heatmap.py
```

### Features
- **Live Indices**: Nifty 50, Nifty 100, Sensex tracking
- **Sector Analysis**: 12+ sector performance monitoring
- **Top Movers**: Best and worst performing stocks
- **Visual Heatmaps**: Sector performance visualization
- **Continuous Monitoring**: Auto-refresh market data
- **Export Data**: Save market data to CSV

## 💻 Usage Examples

### 1. Train Model and Generate Signals
```python
from complete_trading_model import CompleteTradingModel

# Initialize model
model = CompleteTradingModel(
    initial_capital=100000,
    max_position=0.1,
    stop_loss=0.05
)

# Train on historical data
model.train('TCS', period='2y')

# Generate signal for current market
result = model.generate_signal('TCS')
print(f"Signal: {result['signal']}")
print(f"Expected Return: {result['predicted_return']:.4f}")
print(f"Position Size: {result['position_size']:.4f}")
```

### 2. Backtest Strategy
```python
# Run comprehensive backtest
backtest = model.backtest('TCS', period='1y')

print(f"Total Return: {backtest['Total Return']:.2%}")
print(f"Sharpe Ratio: {backtest['Sharpe Ratio']:.2f}")
print(f"Max Drawdown: {backtest['Max Drawdown']:.2%}")
```

### 3. Live Trading Integration
```python
from broker_integration import ZerodhaBroker, AutoTrader

# Setup broker
broker = ZerodhaBroker(
    api_key="your_api_key",
    api_secret="your_api_secret"
)

# Authenticate (manual step required)
login_url = broker.get_login_url()
print(f"Login at: {login_url}")

# After login, generate session
# broker.generate_session("request_token_from_redirect")

# Create auto trader
auto_trader = AutoTrader(model, broker)

# Run strategy on multiple stocks
symbols = ['RELIANCE', 'TCS', 'INFY', 'HDFCBANK']
results = auto_trader.run_strategy(symbols)

for result in results:
    print(f"{result['symbol']}: {result['signal']} (Confidence: {result.get('confidence', 0):.2f})")
```

## ⚠️ Important Warnings

### Risk Management
- **Start Small**: Begin with paper trading or small amounts
- **Test Thoroughly**: Backtest extensively before live trading
- **Monitor Performance**: Regularly review and adjust parameters
- **Set Limits**: Never risk more than you can afford to lose

### API Limitations
- **Rate Limits**: Respect broker API rate limits
- **Market Hours**: APIs work only during market hours
- **Connectivity**: Ensure stable internet connection
- **Credentials**: Keep API credentials secure

## 📈 Performance Optimization

### Model Tuning
```python
# Adjust model parameters
model = CompleteTradingModel(
    max_position=0.05,      # Reduce position size
    stop_loss=0.03,         # Tighter stop loss
    initial_capital=50000   # Smaller capital
)

# Train with more data
model.train('NIFTY50', period='5y')
```

### Feature Selection
```python
# Access feature importance (after training)
feature_importance = model.model.feature_importances_
top_features = sorted(zip(model.features, feature_importance), 
                     key=lambda x: x[1], reverse=True)[:10]
print("Top 10 Features:")
for feature, importance in top_features:
    print(f"{feature}: {importance:.4f}")
```

## 🔍 Troubleshooting

### Common Issues

1. **TA-Lib Installation Error**
   ```bash
   # Install system dependencies first
   brew install ta-lib  # macOS
   sudo apt-get install libta-lib-dev  # Ubuntu
   ```

2. **API Authentication Failed**
   - Check API credentials
   - Verify environment variables
   - Ensure API is enabled in broker account

3. **Model Training Errors**
   - Check internet connection (for data download)
   - Verify stock symbol format
   - Ensure sufficient historical data

4. **Memory Issues**
   - Reduce training period
   - Use fewer features
   - Process stocks individually

## 📚 Advanced Usage

### Custom Indicators
```python
# Add custom technical indicator
def custom_indicator(data):
    return data['Close'].rolling(10).mean() / data['Volume'].rolling(10).mean()

# Integrate into model (modify complete_trading_model.py)
```

### Multi-Asset Portfolio
```python
# Train models for different assets
models = {}
assets = ['NIFTY50', 'BANKNIFTY', 'RELIANCE', 'TCS']

for asset in assets:
    models[asset] = CompleteTradingModel()
    models[asset].train(asset)

# Generate portfolio signals
portfolio_signals = {}
for asset, model in models.items():
    portfolio_signals[asset] = model.generate_signal(asset)
```

## 📞 Support

For issues or questions:
1. Check troubleshooting section
2. Review broker API documentation
3. Test with paper trading first
4. Start with basic model before advanced features

## ⚖️ Disclaimer

This software is for educational purposes only. Trading involves substantial risk of loss. Past performance does not guarantee future results. Always consult with financial advisors before making investment decisions.
