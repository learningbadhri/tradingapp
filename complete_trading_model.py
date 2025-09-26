import pandas as pd
import numpy as np
# Import cert_config first to set SSL environment variables
import cert_config
import yfinance as yf
try:
    import talib
    TALIB_AVAILABLE = True
except ImportError:
    TALIB_AVAILABLE = False
try:
    import xgboost as xgb
    XGB_AVAILABLE = True
except ImportError:
    XGB_AVAILABLE = False
from sklearn.ensemble import RandomForestRegressor, StackingRegressor
from sklearn.linear_model import Ridge
from sklearn.svm import SVR
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import TimeSeriesSplit, train_test_split
from sklearn.metrics import mean_squared_error, r2_score
from scipy.optimize import minimize
import warnings
warnings.filterwarnings('ignore')

class CompleteTradingModel:
    def __init__(self, initial_capital=100000, max_position=0.1, stop_loss=0.05):
        self.scaler = StandardScaler()
        self.model = None
        self.features = None
        self.initial_capital = initial_capital
        self.max_position = max_position
        self.stop_loss = stop_loss
        
    def create_ensemble(self):
        """Create ensemble model"""
        base_models = [
            ('rf', RandomForestRegressor(n_estimators=50, random_state=42)),
            ('xgb', xgb.XGBRegressor(n_estimators=50, random_state=42, verbosity=0)),
            ('ridge', Ridge(alpha=1.0)),
            ('svr', SVR(kernel='rbf', C=1.0))
        ]
        
        return StackingRegressor(
            estimators=base_models,
            final_estimator=Ridge(),
            cv=TimeSeriesSplit(n_splits=3)
        )
    
    def advanced_features(self, data):
        """Comprehensive feature engineering"""
        # Basic technical indicators
        data['sma_5'] = data['Close'].rolling(5).mean()
        data['sma_20'] = data['Close'].rolling(20).mean()
        data['sma_50'] = data['Close'].rolling(50).mean()
        
        # Advanced momentum indicators
        data['macd'], data['macd_signal'], data['macd_hist'] = talib.MACD(data['Close'])
        data['rsi'] = talib.RSI(data['Close'], 14)
        data['stoch_k'], data['stoch_d'] = talib.STOCH(data['High'], data['Low'], data['Close'])
        data['williams_r'] = talib.WILLR(data['High'], data['Low'], data['Close'])
        data['adx'] = talib.ADX(data['High'], data['Low'], data['Close'])
        
        # Volatility indicators
        data['bb_upper'], data['bb_middle'], data['bb_lower'] = talib.BBANDS(data['Close'])
        data['atr'] = talib.ATR(data['High'], data['Low'], data['Close'])
        data['volatility'] = data['Close'].rolling(10).std()
        
        # Volume indicators
        data['obv'] = talib.OBV(data['Close'], data['Volume'])
        data['ad'] = talib.AD(data['High'], data['Low'], data['Close'], data['Volume'])
        
        # Price patterns
        data['doji'] = talib.CDLDOJI(data['Open'], data['High'], data['Low'], data['Close'])
        data['hammer'] = talib.CDLHAMMER(data['Open'], data['High'], data['Low'], data['Close'])
        
        # Lag features
        for lag in [1, 2, 3, 5]:
            data[f'close_lag_{lag}'] = data['Close'].shift(lag)
            data[f'volume_lag_{lag}'] = data['Volume'].shift(lag)
        
        # Rolling statistics
        for window in [5, 10, 20]:
            data[f'close_mean_{window}'] = data['Close'].rolling(window).mean()
            data[f'close_std_{window}'] = data['Close'].rolling(window).std()
        
        # Interaction features
        data['price_volume_ratio'] = data['Close'] / (data['Volume'] + 1)
        data['high_low_ratio'] = data['High'] / data['Low']
        
        # Market regime features
        data['vix_proxy'] = data['Close'].rolling(20).std() / data['Close'].rolling(20).mean()
        data['resistance'] = data['High'].rolling(20).max()
        data['support'] = data['Low'].rolling(20).min()
        data['price_position'] = (data['Close'] - data['support']) / (data['resistance'] - data['support'] + 1e-8)
        
        # Regime detection
        vol_threshold = data['volatility'].rolling(50).quantile(0.7)
        data['high_vol_regime'] = (data['volatility'] > vol_threshold).astype(int)
        data['bull_regime'] = (data['sma_5'] > data['sma_20']).astype(int)
        
        # Sentiment features
        data['price_momentum'] = data['Close'].pct_change(5)
        data['rsi_overbought'] = (data['rsi'] > 70).astype(int)
        data['rsi_oversold'] = (data['rsi'] < 30).astype(int)
        
        # Fourier features
        for freq in [5, 10, 20]:
            data[f'sin_{freq}'] = np.sin(2 * np.pi * np.arange(len(data)) / freq)
            data[f'cos_{freq}'] = np.cos(2 * np.pi * np.arange(len(data)) / freq)
        
        # Target variable
        data['target'] = data['Close'].shift(-1) / data['Close'] - 1
        
        return data.dropna()
    
    def calculate_position_size(self, predicted_return, confidence, volatility):
        """Kelly Criterion position sizing"""
        if confidence <= 0.5 or predicted_return <= 0:
            return 0
        
        win_prob = confidence
        avg_win = abs(predicted_return)
        avg_loss = self.stop_loss
        
        kelly_fraction = (win_prob * avg_win - (1 - win_prob) * avg_loss) / avg_win
        vol_adjusted = kelly_fraction * (0.1 / max(volatility, 0.01))
        
        return min(vol_adjusted, self.max_position)
    
    def train(self, symbol, period='2y'):
        """Train the complete model"""
        # Get data
        stock = yf.Ticker(symbol)
        data = stock.history(period=period)
        
        # Feature engineering
        data = self.advanced_features(data)
        
        # Select features (exclude target and non-numeric)
        numeric_cols = data.select_dtypes(include=[np.number]).columns
        self.features = [col for col in numeric_cols if col != 'target' and not col.startswith('Adj')]
        
        X = data[self.features].fillna(0)
        y = data['target']
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, shuffle=False)
        
        # Scale features
        X_train_scaled = self.scaler.fit_transform(X_train)
        X_test_scaled = self.scaler.transform(X_test)
        
        # Create and train ensemble
        self.model = self.create_ensemble()
        self.model.fit(X_train_scaled, y_train)
        
        # Evaluate
        y_pred = self.model.predict(X_test_scaled)
        mse = mean_squared_error(y_test, y_pred)
        r2 = r2_score(y_test, y_pred)
        
        print(f"Model Performance:")
        print(f"MSE: {mse:.6f}")
        print(f"R²: {r2:.4f}")
        
        return self.model
    
    def predict_with_confidence(self, current_data):
        """Predict return with confidence estimate"""
        features = current_data[self.features].fillna(0).iloc[-1:].values
        features_scaled = self.scaler.transform(features)
        
        # Get prediction from ensemble
        prediction = self.model.predict(features_scaled)[0]
        
        # Estimate confidence (simplified)
        base_predictions = []
        for name, estimator in self.model.estimators_:
            base_pred = estimator.predict(features_scaled)[0]
            base_predictions.append(base_pred)
        
        confidence = 1 - (np.std(base_predictions) / (abs(prediction) + 1e-8))
        confidence = max(0.5, min(0.95, confidence))
        
        return prediction, confidence
    
    def generate_signal(self, symbol):
        """Generate trading signal with position sizing"""
        stock = yf.Ticker(symbol)
        data = stock.history(period='6mo')
        data = self.advanced_features(data)
        
        predicted_return, confidence = self.predict_with_confidence(data)
        current_volatility = data['volatility'].iloc[-1]
        
        position_size = self.calculate_position_size(predicted_return, confidence, current_volatility)
        
        if predicted_return > 0.01 and position_size > 0.01:
            signal = "BUY"
        elif predicted_return < -0.01:
            signal = "SELL"
        else:
            signal = "HOLD"
        
        return {
            'signal': signal,
            'predicted_return': predicted_return,
            'confidence': confidence,
            'position_size': position_size,
            'volatility': current_volatility
        }
    
    def backtest(self, symbol, period='1y'):
        """Comprehensive backtesting"""
        stock = yf.Ticker(symbol)
        data = stock.history(period=period)
        data = self.advanced_features(data)
        
        portfolio_value = [self.initial_capital]
        position = 0
        signals = []
        
        for i in range(50, len(data)-1):  # Start after feature calculation period
            current_data = data.iloc[:i+1]
            
            try:
                result = self.predict_with_confidence(current_data)
                predicted_return, confidence = result
                
                position_size = self.calculate_position_size(
                    predicted_return, confidence, 
                    current_data['volatility'].iloc[-1]
                )
                
                if predicted_return > 0.01 and position_size > 0.01:
                    new_position = position_size
                    signal = 'BUY'
                elif predicted_return < -0.01:
                    new_position = -position_size
                    signal = 'SELL'
                else:
                    new_position = 0
                    signal = 'HOLD'
                
                signals.append(signal)
                
                # Calculate returns
                price_change = (data['Close'].iloc[i+1] - data['Close'].iloc[i]) / data['Close'].iloc[i]
                transaction_cost = abs(new_position - position) * 0.001
                
                new_value = portfolio_value[-1] * (1 + position * price_change) - transaction_cost * portfolio_value[-1]
                portfolio_value.append(new_value)
                
                position = new_position
                
            except:
                signals.append('HOLD')
                portfolio_value.append(portfolio_value[-1])
        
        # Calculate metrics
        returns = pd.Series(portfolio_value).pct_change().dropna()
        total_return = (portfolio_value[-1] / portfolio_value[0]) - 1
        sharpe_ratio = returns.mean() / returns.std() * np.sqrt(252) if returns.std() > 0 else 0
        max_drawdown = ((pd.Series(portfolio_value) / pd.Series(portfolio_value).cummax()) - 1).min()
        
        return {
            'Total Return': total_return,
            'Sharpe Ratio': sharpe_ratio,
            'Max Drawdown': max_drawdown,
            'Volatility': returns.std() * np.sqrt(252),
            'Portfolio Values': portfolio_value,
            'Signals': signals
        }

# Usage example
if __name__ == "__main__":
    model = CompleteTradingModel()
    
    # Train model
    print("Training model...")
    model.train('AAPL')
    
    # Generate signal
    print("\nGenerating signal...")
    result = model.generate_signal('AAPL')
    print(f"Signal: {result['signal']}")
    print(f"Expected Return: {result['predicted_return']:.4f}")
    print(f"Confidence: {result['confidence']:.4f}")
    print(f"Position Size: {result['position_size']:.4f}")
    
    # Backtest
    print("\nBacktesting...")
    backtest_results = model.backtest('AAPL')
    print(f"Total Return: {backtest_results['Total Return']:.4f}")
    print(f"Sharpe Ratio: {backtest_results['Sharpe Ratio']:.4f}")
    print(f"Max Drawdown: {backtest_results['Max Drawdown']:.4f}")
