from sklearn.ensemble import VotingRegressor, StackingRegressor
from sklearn.linear_model import Ridge, Lasso
from sklearn.svm import SVR
import xgboost as xgb
from sklearn.model_selection import TimeSeriesSplit
import warnings
warnings.filterwarnings('ignore')

class EnsembleModel:
    def __init__(self):
        self.ensemble = None
        
    def create_ensemble(self):
        """Create ensemble of different algorithms"""
        base_models = [
            ('rf', RandomForestRegressor(n_estimators=50, random_state=42)),
            ('xgb', xgb.XGBRegressor(n_estimators=50, random_state=42)),
            ('ridge', Ridge(alpha=1.0)),
            ('svr', SVR(kernel='rbf', C=1.0))
        ]
        
        meta_model = Ridge()
        
        self.ensemble = StackingRegressor(
            estimators=base_models,
            final_estimator=meta_model,
            cv=TimeSeriesSplit(n_splits=3)
        )
        
        return self.ensemble
    
    def feature_engineering(self, data):
        """Advanced feature engineering"""
        # Lag features
        for lag in [1, 2, 3, 5]:
            data[f'close_lag_{lag}'] = data['Close'].shift(lag)
            data[f'volume_lag_{lag}'] = data['Volume'].shift(lag)
        
        # Rolling statistics
        for window in [5, 10, 20]:
            data[f'close_mean_{window}'] = data['Close'].rolling(window).mean()
            data[f'close_std_{window}'] = data['Close'].rolling(window).std()
            data[f'volume_mean_{window}'] = data['Volume'].rolling(window).mean()
        
        # Interaction features
        data['price_volume_ratio'] = data['Close'] / data['Volume']
        data['high_low_ratio'] = data['High'] / data['Low']
        
        # Fourier features for cyclical patterns
        for freq in [5, 10, 20]:
            data[f'sin_{freq}'] = np.sin(2 * np.pi * np.arange(len(data)) / freq)
            data[f'cos_{freq}'] = np.cos(2 * np.pi * np.arange(len(data)) / freq)
        
        return data
    
    def regime_detection(self, data):
        """Detect market regimes using HMM-like approach"""
        returns = data['Close'].pct_change()
        
        # Simple regime classification based on volatility
        vol_threshold = returns.rolling(20).std().quantile(0.7)
        data['high_vol_regime'] = (returns.rolling(20).std() > vol_threshold).astype(int)
        
        # Trend regime
        sma_short = data['Close'].rolling(10).mean()
        sma_long = data['Close'].rolling(50).mean()
        data['bull_regime'] = (sma_short > sma_long).astype(int)
        
        return data

# Updated requirements
additional_requirements = """
talib>=0.4.0
xgboost>=1.6.0
scipy>=1.9.0
"""
