import numpy as np
import pandas as pd
from scipy.optimize import minimize

class RiskManager:
    def __init__(self, max_position_size=0.1, stop_loss=0.05):
        self.max_position_size = max_position_size
        self.stop_loss = stop_loss
        
    def calculate_position_size(self, predicted_return, confidence, volatility):
        """Kelly Criterion for position sizing"""
        if confidence <= 0.5 or predicted_return <= 0:
            return 0
        
        win_prob = confidence
        avg_win = abs(predicted_return)
        avg_loss = self.stop_loss
        
        kelly_fraction = (win_prob * avg_win - (1 - win_prob) * avg_loss) / avg_win
        
        # Apply volatility adjustment
        vol_adjusted = kelly_fraction * (0.1 / volatility) if volatility > 0 else 0
        
        return min(vol_adjusted, self.max_position_size)
    
    def portfolio_optimization(self, returns, predictions):
        """Mean-variance optimization"""
        n_assets = len(returns.columns)
        
        def objective(weights):
            portfolio_return = np.sum(weights * predictions)
            portfolio_vol = np.sqrt(np.dot(weights.T, np.dot(returns.cov(), weights)))
            return -portfolio_return / portfolio_vol  # Negative Sharpe ratio
        
        constraints = ({'type': 'eq', 'fun': lambda x: np.sum(x) - 1})
        bounds = tuple((0, 0.3) for _ in range(n_assets))
        
        result = minimize(objective, np.ones(n_assets)/n_assets, 
                         method='SLSQP', bounds=bounds, constraints=constraints)
        
        return result.x if result.success else np.ones(n_assets)/n_assets

class BacktestEngine:
    def __init__(self, initial_capital=100000):
        self.initial_capital = initial_capital
        
    def backtest(self, signals, prices, transaction_cost=0.001):
        """Simple backtesting framework"""
        portfolio_value = [self.initial_capital]
        position = 0
        
        for i in range(1, len(signals)):
            if signals.iloc[i] == 'BUY' and position <= 0:
                position = 1
                cost = portfolio_value[-1] * transaction_cost
            elif signals.iloc[i] == 'SELL' and position >= 0:
                position = -1
                cost = portfolio_value[-1] * transaction_cost
            else:
                cost = 0
                
            price_change = (prices.iloc[i] - prices.iloc[i-1]) / prices.iloc[i-1]
            new_value = portfolio_value[-1] * (1 + position * price_change) - cost
            portfolio_value.append(new_value)
            
        return pd.Series(portfolio_value)
    
    def calculate_metrics(self, portfolio_values):
        """Calculate performance metrics"""
        returns = portfolio_values.pct_change().dropna()
        
        total_return = (portfolio_values.iloc[-1] / portfolio_values.iloc[0]) - 1
        sharpe_ratio = returns.mean() / returns.std() * np.sqrt(252)
        max_drawdown = ((portfolio_values / portfolio_values.cummax()) - 1).min()
        
        return {
            'Total Return': total_return,
            'Sharpe Ratio': sharpe_ratio,
            'Max Drawdown': max_drawdown,
            'Volatility': returns.std() * np.sqrt(252)
        }
