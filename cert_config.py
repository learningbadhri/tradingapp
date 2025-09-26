import os
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

# Certificate configuration
USE_CERTIFICATE = os.getenv('USE_ZSCALER_CERT', 'false').lower() == 'true'
ZSCALER_CERT_PATH = '/Users/badhrinath.srinivasan/Downloads/ZscalerRootCerts-Feb2025/ZscalerRootCertificate-2048-SHA256-Feb2025.crt'

# Set SSL environment variables for curl-cffi (used by yfinance) only if enabled
if USE_CERTIFICATE and os.path.exists(ZSCALER_CERT_PATH):
    os.environ['CURL_CA_BUNDLE'] = ZSCALER_CERT_PATH
    os.environ['REQUESTS_CA_BUNDLE'] = ZSCALER_CERT_PATH
    os.environ['SSL_CERT_FILE'] = ZSCALER_CERT_PATH
    print(f"✓ Using Zscaler certificate: {ZSCALER_CERT_PATH}")
else:
    print("✓ Using default SSL certificates")

def get_session_with_cert():
    """Create requests session with optional Zscaler certificate"""
    session = requests.Session()
    
    # Configure certificate only if enabled
    if USE_CERTIFICATE and os.path.exists(ZSCALER_CERT_PATH):
        session.verify = ZSCALER_CERT_PATH
    
    # Add retry strategy
    retry_strategy = Retry(
        total=3,
        backoff_factor=1,
        status_forcelist=[429, 500, 502, 503, 504]
    )
    
    adapter = HTTPAdapter(max_retries=retry_strategy)
    session.mount("http://", adapter)
    session.mount("https://", adapter)
    
    return session

# Global session instance
session = get_session_with_cert()
