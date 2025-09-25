import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score
import yfinance as yf

class TradingRegressionModel:
    def __init__(self):
        self.model = LinearRegression()
        self.features = None
        
    def prepare_features(self, data):
        """Create technical indicators as features"""
        data['sma_5'] = data['Close'].rolling(5).mean()
        data['sma_20'] = data['Close'].rolling(20).mean()
        data['rsi'] = self.calculate_rsi(data['Close'])
        data['volatility'] = data['Close'].rolling(10).std()
        data['price_change'] = data['Close'].pct_change()
        
        # Target: next day's return
        data['target'] = data['Close'].shift(-1) / data['Close'] - 1
        
        return data.dropna()
    
    def calculate_rsi(self, prices, period=14):
        """Calculate RSI indicator"""
        delta = prices.diff()
        gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
        loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
        rs = gain / loss
        return 100 - (100 / (1 + rs))
    
    def train(self, symbol, period='1y'):
        """Train model on historical data"""
        # Get data
        stock = yf.Ticker(symbol)
        data = stock.history(period=period)
        
        # Prepare features
        data = self.prepare_features(data)
        
        # Select features
        self.features = ['sma_5', 'sma_20', 'rsi', 'volatility', 'price_change']
        X = data[self.features]
        y = data['target']
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        # Train model
        self.model.fit(X_train, y_train)
        
        # Evaluate
        y_pred = self.model.predict(X_test)
        mse = mean_squared_error(y_test, y_pred)
        r2 = r2_score(y_test, y_pred)
        
        print(f"Model Performance:")
        print(f"MSE: {mse:.6f}")
        print(f"R²: {r2:.4f}")
        
        return self.model
    
    def predict_return(self, current_data):
        """Predict next period return"""
        if self.features is None:
            raise ValueError("Model not trained yet")
        
        features = current_data[self.features].iloc[-1:]
        return self.model.predict(features)[0]
    
    def generate_signal(self, symbol):
        """Generate buy/sell signal"""
        stock = yf.Ticker(symbol)
        data = stock.history(period='3mo')
        data = self.prepare_features(data)
        
        predicted_return = self.predict_return(data)
        
        if predicted_return > 0.02:  # 2% threshold
            return "BUY", predicted_return
        elif predicted_return < -0.02:
            return "SELL", predicted_return
        else:
            return "HOLD", predicted_return

# Usage example
if __name__ == "__main__":
    model = TradingRegressionModel()
    
    # Train on Apple stock
    model.train('AAPL')
    
    # Generate signal
    signal, expected_return = model.generate_signal('AAPL')
    print(f"\nSignal: {signal}")
    print(f"Expected Return: {expected_return:.4f}")
