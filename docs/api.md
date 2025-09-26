# API Documentation

## Broker Integration

### Zerodha Setup

1. **Get API Credentials**
   - Visit [Kite Connect](https://kite.trade/)
   - Create developer account
   - Generate API key and secret

2. **Configuration**
```python
from broker_integration import ZerodhaBroker

broker = ZerodhaBroker(
    api_key="your_api_key",
    api_secret="your_api_secret"
)
```

3. **Authentication Flow**
```python
# Get login URL
login_url = broker.get_login_url()
print(f"Visit: {login_url}")

# After login, get request token and generate session
access_token = broker.generate_session(request_token)
```

### ICICI Setup

1. **Get API Access**
   - Contact ICICI Direct for API access
   - Complete KYC and documentation

2. **Configuration**
```python
from broker_integration import ICICIBroker

broker = ICICIBroker(
    api_key="your_api_key",
    session_token="your_session_token"
)
```

## Trading Model API

### TradingModel Class

#### Methods

**predict_signal(symbol)**
```python
signal = model.predict_signal('RELIANCE.NS')
# Returns: 'BUY', 'SELL', or 'HOLD'
```

**get_technical_indicators(symbol)**
```python
indicators = model.get_technical_indicators('TCS.NS')
# Returns: dict with RSI, MACD, Bollinger Bands, etc.
```

**calculate_position_size(symbol, risk_pct)**
```python
size = model.calculate_position_size('INFY.NS', 0.02)
# Returns: number of shares to buy
```

## Market Monitor API

### MarketMonitor Class

#### Methods

**get_market_data(symbols)**
```python
data = monitor.get_market_data({'NIFTY': '^NSEI'})
# Returns: dict with price, change, volume
```

**get_top_movers(stocks, limit)**
```python
gainers, losers = monitor.get_top_movers(stocks, 10)
# Returns: top gaining and losing stocks
```

**get_sector_analysis()**
```python
analysis = monitor.get_sector_analysis()
# Returns: sector performance analysis
```

## Error Handling

### Common Errors

1. **SSL Certificate Issues**
```python
# Enable certificate usage
export USE_ZSCALER_CERT=true
```

2. **API Rate Limits**
```python
# Built-in retry mechanism handles most cases
# Reduce request frequency if needed
```

3. **Market Data Unavailable**
```python
try:
    data = yf.download('RELIANCE.NS')
except Exception as e:
    print(f"Data fetch failed: {e}")
```

## Rate Limits

- **Zerodha**: 3 requests/second
- **Yahoo Finance**: No official limit, use responsibly
- **Market Data**: Cache results to minimize requests
