# SSL Certificate Configuration

## Zscaler Certificate Setup

### Overview
When your network uses Zscaler for SSL inspection, you need to configure the application to use Zscaler's root certificate for HTTPS connections.

### Configuration

#### 1. Certificate Location
Ensure your Zscaler certificate is at:
```
/Users/badhrinath.srinivasan/Downloads/ZscalerRootCerts-Feb2025/ZscalerRootCertificate-2048-SHA256-Feb2025.crt
```

#### 2. Enable Certificate Usage
```bash
# Method 1: Environment variable
export USE_ZSCALER_CERT=true

# Method 2: Use helper script
./set_cert.sh
```

#### 3. Disable Certificate Usage
```bash
# Method 1: Environment variable
export USE_ZSCALER_CERT=false

# Method 2: Use helper script
./unset_cert.sh
```

### Testing Certificate Setup

Run the certificate test:
```bash
python test_cert.py
```

Expected output:
```
Certificate Configuration Test
========================================
✓ Certificate file found: /path/to/certificate.crt
✓ HTTPS connection successful
```

### Affected Components

The certificate configuration affects:
- **Broker API calls** (Zerodha/ICICI)
- **Market data downloads** (yfinance)
- **All HTTPS requests** in the application

### Files Modified

1. **cert_config.py** - Certificate configuration module
2. **broker_integration.py** - Uses certificate for API calls
3. **complete_trading_model.py** - Uses certificate for market data
4. **market_monitor.py** - Uses certificate for data fetching

### Troubleshooting

#### Certificate Not Found
```bash
# Check if certificate exists
ls -la /Users/badhrinath.srinivasan/Downloads/ZscalerRootCerts-Feb2025/

# Update path in cert_config.py if needed
ZSCALER_CERT_PATH = '/new/path/to/certificate.crt'
```

#### SSL Errors Persist
```bash
# Try disabling certificate usage
export USE_ZSCALER_CERT=false

# Or check certificate validity
openssl x509 -in certificate.crt -text -noout
```

#### Environment Variable Not Set
```bash
# Check current setting
echo $USE_ZSCALER_CERT

# Set for current session
export USE_ZSCALER_CERT=true

# Set permanently (add to ~/.bashrc or ~/.zshrc)
echo 'export USE_ZSCALER_CERT=true' >> ~/.bashrc
```

### Manual Configuration

If you need to change the certificate path:

1. Edit `cert_config.py`:
```python
ZSCALER_CERT_PATH = '/your/custom/path/certificate.crt'
```

2. Restart the application:
```bash
source venv/bin/activate
streamlit run dashboard_simple.py
```
