import os
from dataclasses import dataclass
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

@dataclass
class BrokerConfig:
    """Configuration for broker APIs"""
    
    # Zerodha Kite API
    ZERODHA_API_KEY = os.getenv('ZERODHA_API_KEY', '')
    ZERODHA_API_SECRET = os.getenv('ZERODHA_API_SECRET', '')
    
    # ICICI Direct API
    ICICI_API_KEY = os.getenv('ICICI_API_KEY', '')
    ICICI_API_SECRET = os.getenv('ICICI_API_SECRET', '')
    ICICI_USER_ID = os.getenv('ICICI_USER_ID', '')
    ICICI_PASSWORD = os.getenv('ICICI_PASSWORD', '')

# Setup instructions
setup_instructions = """
SETUP INSTRUCTIONS:

1. ZERODHA KITE API:
   - Visit: https://kite.trade/
   - Create developer account
   - Get API key and secret
   - Set environment variables:
     export ZERODHA_API_KEY="your_api_key"
     export ZERODHA_API_SECRET="your_api_secret"

2. ICICI DIRECT API:
   - Visit: https://www.icicidirect.com/
   - Apply for API access
   - Get credentials
   - Set environment variables:
     export ICICI_API_KEY="your_api_key"
     export ICICI_API_SECRET="your_api_secret"
     export ICICI_USER_ID="your_user_id"
     export ICICI_PASSWORD="your_password"

3. ALTERNATIVE BROKERS:
   - Upstox: https://upstox.com/developer/
   - Angel Broking: https://smartapi.angelbroking.com/
   - 5paisa: https://www.5paisa.com/developerapi

4. PAPER TRADING (RECOMMENDED FOR TESTING):
   - Use demo accounts first
   - Test with small amounts
   - Validate strategy performance
"""

print(setup_instructions)
