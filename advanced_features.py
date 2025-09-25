import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.preprocessing import StandardScaler
import talib

class AdvancedTradingModel:
    def __init__(self):
        self.model = RandomForestRegressor(n_estimators=100, random_state=42)
        self.scaler = StandardScaler()
        
    def advanced_features(self, data):
        """Add sophisticated technical indicators"""
        # Momentum indicators
        data['macd'], data['macd_signal'], data['macd_hist'] = talib.MACD(data['Close'])
        data['stoch_k'], data['stoch_d'] = talib.STOCH(data['High'], data['Low'], data['Close'])
        data['williams_r'] = talib.WILLR(data['High'], data['Low'], data['Close'])
        
        # Volatility indicators
        data['bb_upper'], data['bb_middle'], data['bb_lower'] = talib.BBANDS(data['Close'])
        data['atr'] = talib.ATR(data['High'], data['Low'], data['Close'])
        
        # Volume indicators
        data['obv'] = talib.OBV(data['Close'], data['Volume'])
        data['ad'] = talib.AD(data['High'], data['Low'], data['Close'], data['Volume'])
        
        # Price patterns
        data['doji'] = talib.CDLDOJI(data['Open'], data['High'], data['Low'], data['Close'])
        data['hammer'] = talib.CDLHAMMER(data['Open'], data['High'], data['Low'], data['Close'])
        
        return data
    
    def market_regime_features(self, data):
        """Add market regime indicators"""
        # Trend strength
        data['adx'] = talib.ADX(data['High'], data['Low'], data['Close'])
        
        # Market volatility regime
        data['vix_proxy'] = data['Close'].rolling(20).std() / data['Close'].rolling(20).mean()
        
        # Support/Resistance levels
        data['resistance'] = data['High'].rolling(20).max()
        data['support'] = data['Low'].rolling(20).min()
        data['price_position'] = (data['Close'] - data['support']) / (data['resistance'] - data['support'])
        
        return data
    
    def sentiment_features(self, data):
        """Add sentiment-based features"""
        # Fear & Greed proxy
        data['price_momentum'] = data['Close'].pct_change(5)
        data['volume_momentum'] = data['Volume'].pct_change(5)
        
        # Overbought/Oversold conditions
        data['rsi_14'] = talib.RSI(data['Close'], 14)
        data['rsi_overbought'] = (data['rsi_14'] > 70).astype(int)
        data['rsi_oversold'] = (data['rsi_14'] < 30).astype(int)
        
        return data
