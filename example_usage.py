#!/usr/bin/env python3
"""
Example Usage Script for AI Trading System
Run this script to see the trading system in action
"""

from complete_trading_model import CompleteTradingModel
from broker_integration import ZerodhaBroker, AutoTrader
import os

def example_1_basic_model():
    """Example 1: Basic model training and signal generation"""
    print("=" * 50)
    print("EXAMPLE 1: Basic Model Usage")
    print("=" * 50)
    
    # Create model
    model = CompleteTradingModel()
    
    # Train on Indian stock (NSE)
    print("Training model on RELIANCE...")
    try:
        model.train('RELIANCE.NS', period='1y')
        
        # Generate signal
        print("\nGenerating trading signal...")
        signal = model.generate_signal('RELIANCE.NS')
        
        print(f"📊 Signal: {signal['signal']}")
        print(f"🎯 Confidence: {signal['confidence']:.2%}")
        print(f"📈 Expected Return: {signal['predicted_return']:.2%}")
        print(f"💰 Position Size: {signal['position_size']:.2%}")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        print("💡 Try using US stocks like 'AAPL' if Indian stocks fail")

def example_2_backtesting():
    """Example 2: Backtesting strategy performance"""
    print("\n" + "=" * 50)
    print("EXAMPLE 2: Backtesting")
    print("=" * 50)
    
    model = CompleteTradingModel()
    
    try:
        # Train model
        print("Training model for backtesting...")
        model.train('TCS.NS', period='1y')
        
        # Run backtest
        print("Running backtest...")
        results = model.backtest('TCS.NS', period='6mo')
        
        print(f"📊 Backtest Results:")
        print(f"💰 Total Return: {results['Total Return']:.2%}")
        print(f"📈 Sharpe Ratio: {results['Sharpe Ratio']:.2f}")
        print(f"📉 Max Drawdown: {results['Max Drawdown']:.2%}")
        print(f"🎢 Volatility: {results['Volatility']:.2%}")
        
    except Exception as e:
        print(f"❌ Error: {e}")

def example_3_multiple_stocks():
    """Example 3: Analyze multiple stocks"""
    print("\n" + "=" * 50)
    print("EXAMPLE 3: Multiple Stock Analysis")
    print("=" * 50)
    
    # Indian stocks (NSE)
    stocks = ['RELIANCE.NS', 'TCS.NS', 'INFY.NS', 'HDFCBANK.NS']
    
    model = CompleteTradingModel()
    
    print("Analyzing multiple stocks...")
    for stock in stocks:
        try:
            print(f"\n📊 Analyzing {stock}...")
            
            # Quick train (smaller period for demo)
            model.train(stock, period='6mo')
            signal = model.generate_signal(stock)
            
            print(f"   Signal: {signal['signal']} | "
                  f"Confidence: {signal['confidence']:.1%} | "
                  f"Return: {signal['predicted_return']:.2%}")
            
        except Exception as e:
            print(f"   ❌ Error with {stock}: {e}")

def example_4_paper_trading():
    """Example 4: Paper trading simulation"""
    print("\n" + "=" * 50)
    print("EXAMPLE 4: Paper Trading Simulation")
    print("=" * 50)
    
    class PaperBroker:
        def __init__(self):
            self.portfolio = {'cash': 100000, 'positions': {}}
        
        def place_order(self, symbol, quantity, transaction_type="BUY"):
            print(f"📝 PAPER TRADE: {transaction_type} {quantity} shares of {symbol}")
            return {"status": "success", "order_id": f"PAPER_{symbol}"}
        
        def get_holdings(self):
            return self.portfolio
    
    # Setup paper trading
    model = CompleteTradingModel()
    paper_broker = PaperBroker()
    
    try:
        # Train model
        model.train('AAPL', period='6mo')  # Use US stock for reliability
        
        # Simulate trading
        signal = model.generate_signal('AAPL')
        
        if signal['confidence'] > 0.6:  # Only trade if confident
            if signal['signal'] == 'BUY':
                paper_broker.place_order('AAPL', 10, 'BUY')
            elif signal['signal'] == 'SELL':
                paper_broker.place_order('AAPL', 10, 'SELL')
        else:
            print("📝 PAPER TRADE: HOLD (Low confidence)")
            
    except Exception as e:
        print(f"❌ Error: {e}")

def example_5_broker_setup():
    """Example 5: Broker integration setup (demo only)"""
    print("\n" + "=" * 50)
    print("EXAMPLE 5: Broker Integration Setup")
    print("=" * 50)
    
    # Check if API credentials are set
    zerodha_key = os.getenv('ZERODHA_API_KEY')
    zerodha_secret = os.getenv('ZERODHA_API_SECRET')
    
    if zerodha_key and zerodha_secret:
        print("✅ Zerodha API credentials found")
        
        # Demo broker setup (don't actually connect)
        print("🔗 Broker setup example:")
        print(f"   API Key: {zerodha_key[:8]}...")
        print(f"   API Secret: {zerodha_secret[:8]}...")
        
        broker = ZerodhaBroker(
            api_key=zerodha_key,
            api_secret=zerodha_secret
        )
        
        login_url = broker.get_login_url()
        print(f"🌐 Login URL: {login_url}")
        print("📝 Next steps:")
        print("   1. Open login URL in browser")
        print("   2. Login with Zerodha credentials")
        print("   3. Copy request_token from redirect URL")
        print("   4. Use broker.generate_session(request_token)")
        
    else:
        print("❌ Zerodha API credentials not found")
        print("💡 Set environment variables:")
        print("   export ZERODHA_API_KEY='your_api_key'")
        print("   export ZERODHA_API_SECRET='your_api_secret'")

def main():
    """Run all examples"""
    print("🤖 AI Trading System - Example Usage")
    print("🚀 Running demonstration examples...")
    
    try:
        example_1_basic_model()
        example_2_backtesting()
        example_3_multiple_stocks()
        example_4_paper_trading()
        example_5_broker_setup()
        
        print("\n" + "=" * 50)
        print("✅ All examples completed!")
        print("📚 Check README.md for detailed documentation")
        print("⚠️  Remember: Start with paper trading before live trading")
        print("=" * 50)
        
    except KeyboardInterrupt:
        print("\n❌ Examples interrupted by user")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")

if __name__ == "__main__":
    main()
