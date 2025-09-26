import requests
import hashlib
import hmac
import json
from datetime import datetime
import pandas as pd
from cert_config import session

class ZerodhaBroker:
    def __init__(self, api_key, api_secret, access_token=None):
        self.api_key = api_key
        self.api_secret = api_secret
        self.access_token = access_token
        self.base_url = "https://api.kite.trade"
        
    def get_login_url(self):
        """Get Zerodha login URL"""
        return f"https://kite.zerodha.com/connect/login?api_key={self.api_key}"
    
    def generate_session(self, request_token):
        """Generate access token"""
        checksum = hashlib.sha256((self.api_key + request_token + self.api_secret).encode()).hexdigest()
        
        response = session.post(f"{self.base_url}/session/token", data={
            "api_key": self.api_key,
            "request_token": request_token,
            "checksum": checksum
        })
        
        if response.status_code == 200:
            data = response.json()
            self.access_token = data['data']['access_token']
            return self.access_token
        else:
            raise Exception(f"Authentication failed: {response.text}")
    
    def get_headers(self):
        """Get request headers"""
        return {
            "X-Kite-Version": "3",
            "Authorization": f"token {self.api_key}:{self.access_token}"
        }
    
    def get_positions(self):
        """Get current positions"""
        response = session.get(f"{self.base_url}/portfolio/positions", headers=self.get_headers())
        return response.json()['data'] if response.status_code == 200 else []
    
    def get_holdings(self):
        """Get current holdings"""
        response = session.get(f"{self.base_url}/portfolio/holdings", headers=self.get_headers())
        return response.json()['data'] if response.status_code == 200 else []
    
    def place_order(self, symbol, quantity, order_type="MARKET", transaction_type="BUY"):
        """Place order"""
        order_data = {
            "tradingsymbol": symbol,
            "exchange": "NSE",
            "transaction_type": transaction_type,
            "order_type": order_type,
            "quantity": quantity,
            "product": "MIS",
            "validity": "DAY"
        }
        
        response = requests.post(f"{self.base_url}/orders/regular", 
                               data=order_data, headers=self.get_headers())
        return response.json()
    
    def get_quote(self, symbol):
        """Get live quote"""
        response = requests.get(f"{self.base_url}/quote?i=NSE:{symbol}", headers=self.get_headers())
        return response.json()['data'] if response.status_code == 200 else {}

class ICICIBroker:
    def __init__(self, api_key, api_secret, session_token=None):
        self.api_key = api_key
        self.api_secret = api_secret
        self.session_token = session_token
        self.base_url = "https://api.icicidirect.com"
        
    def login(self, user_id, password):
        """Login to ICICI Direct"""
        login_data = {
            "LoginId": user_id,
            "Password": password
        }
        
        response = requests.post(f"{self.base_url}/breezeapi/api/v1/customerlogin", 
                               json=login_data)
        
        if response.status_code == 200:
            data = response.json()
            self.session_token = data.get('Success', {}).get('session_token')
            return self.session_token
        else:
            raise Exception(f"ICICI login failed: {response.text}")
    
    def get_headers(self):
        """Get request headers"""
        return {
            "Content-Type": "application/json",
            "X-SessionToken": self.session_token,
            "apikey": self.api_key
        }
    
    def get_portfolio(self):
        """Get portfolio holdings"""
        response = requests.get(f"{self.base_url}/breezeapi/api/v1/portfolioholdings", 
                              headers=self.get_headers())
        return response.json() if response.status_code == 200 else {}
    
    def place_order(self, stock_code, quantity, action="buy", order_type="market"):
        """Place order"""
        order_data = {
            "stock_code": stock_code,
            "exchange_code": "NSE",
            "product": "cash",
            "action": action,
            "order_type": order_type,
            "quantity": str(quantity),
            "validity": "day"
        }
        
        response = requests.post(f"{self.base_url}/breezeapi/api/v1/order", 
                               json=order_data, headers=self.get_headers())
        return response.json()
    
    def get_quote(self, stock_code):
        """Get live quote"""
        response = requests.get(f"{self.base_url}/breezeapi/api/v1/getquotes", 
                              params={"stock_code": stock_code, "exchange_code": "NSE"},
                              headers=self.get_headers())
        return response.json() if response.status_code == 200 else {}

class TradingExecutor:
    def __init__(self, broker):
        self.broker = broker
        
    def execute_signal(self, signal_data):
        """Execute trading signal"""
        symbol = signal_data.get('symbol', 'RELIANCE')
        signal = signal_data.get('signal')
        position_size = signal_data.get('position_size', 0.01)
        
        # Get current price for quantity calculation
        if isinstance(self.broker, ZerodhaBroker):
            quote = self.broker.get_quote(symbol)
            price = quote.get(f'NSE:{symbol}', {}).get('last_price', 100)
        else:
            quote = self.broker.get_quote(symbol)
            price = quote.get('Success', {}).get('ltp', 100)
        
        # Calculate quantity (assuming ₹100,000 portfolio)
        portfolio_value = 100000
        quantity = int((portfolio_value * position_size) / price)
        
        if signal == 'BUY' and quantity > 0:
            result = self.broker.place_order(symbol, quantity, transaction_type="BUY")
            return f"BUY order placed: {quantity} shares of {symbol}"
            
        elif signal == 'SELL' and quantity > 0:
            result = self.broker.place_order(symbol, quantity, transaction_type="SELL")
            return f"SELL order placed: {quantity} shares of {symbol}"
            
        return "No action taken"
    
    def get_portfolio_status(self):
        """Get current portfolio"""
        if isinstance(self.broker, ZerodhaBroker):
            holdings = self.broker.get_holdings()
            positions = self.broker.get_positions()
            return {"holdings": holdings, "positions": positions}
        else:
            portfolio = self.broker.get_portfolio()
            return portfolio

# Integration with trading model
class AutoTrader:
    def __init__(self, trading_model, broker):
        self.model = trading_model
        self.executor = TradingExecutor(broker)
        
    def run_strategy(self, symbols):
        """Run automated trading strategy"""
        results = []
        
        for symbol in symbols:
            try:
                # Generate signal
                signal_data = self.model.generate_signal(symbol)
                signal_data['symbol'] = symbol
                
                # Execute if confidence is high
                if signal_data['confidence'] > 0.7:
                    execution_result = self.executor.execute_signal(signal_data)
                    results.append({
                        'symbol': symbol,
                        'signal': signal_data['signal'],
                        'confidence': signal_data['confidence'],
                        'execution': execution_result
                    })
                    
            except Exception as e:
                results.append({
                    'symbol': symbol,
                    'error': str(e)
                })
        
        return results

# Usage example
if __name__ == "__main__":
    # Zerodha setup
    zerodha = ZerodhaBroker(
        api_key="your_api_key",
        api_secret="your_api_secret"
    )
    
    # Get login URL (manual step)
    print("Login URL:", zerodha.get_login_url())
    
    # After login, use request token to get access token
    # request_token = "your_request_token_from_redirect"
    # zerodha.generate_session(request_token)
    
    # ICICI setup
    icici = ICICIBroker(
        api_key="your_api_key",
        api_secret="your_api_secret"
    )
    
    # Login
    # icici.login("your_user_id", "your_password")
    
    # Integration with trading model
    # from complete_trading_model import CompleteTradingModel
    # model = CompleteTradingModel()
    # model.train('RELIANCE')
    
    # auto_trader = AutoTrader(model, zerodha)
    # results = auto_trader.run_strategy(['RELIANCE', 'TCS', 'INFY'])
    # print(results)
