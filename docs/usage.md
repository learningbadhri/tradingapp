# Usage Guide

## Running the Application

### Dashboard (Recommended)
```bash
source venv/bin/activate
streamlit run dashboard_simple.py
```

### Command Line Tools

#### Market Monitor
```bash
python market_monitor.py
```

#### Trading Model
```bash
python complete_trading_model.py
```

## Dashboard Features

### 1. Market Overview
- Real-time market indices (NIFTY, SENSEX)
- Sector performance heatmap
- Top gainers/losers

### 2. Trading Signals
- ML-generated buy/sell signals
- Technical indicator analysis
- Risk assessment

### 3. Portfolio Management
- Position tracking
- P&L analysis
- Risk metrics

## Trading Model Usage

### Basic Prediction
```python
from complete_trading_model import TradingModel

model = TradingModel()
signal = model.predict_signal('RELIANCE.NS')
print(f"Signal: {signal}")
```

### Batch Analysis
```python
stocks = ['TCS.NS', 'INFY.NS', 'HDFCBANK.NS']
signals = model.batch_predict(stocks)
```

## Market Monitor Usage

### Real-time Monitoring
```python
from market_monitor import MarketMonitor

monitor = MarketMonitor()
monitor.display_market_summary()
```

### Continuous Updates
```python
monitor.continuous_monitor(interval=300)  # 5 minutes
```

## Best Practices

1. **Paper Trading First**: Test strategies before live trading
2. **Risk Management**: Never risk more than 2% per trade
3. **Diversification**: Don't put all capital in one stock
4. **Regular Updates**: Keep market data fresh
5. **Backtesting**: Validate strategies on historical data
