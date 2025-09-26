#!/usr/bin/env python3
"""
Market Monitor - Track Nifty 100, Sensex and Sector Performance
Real-time monitoring of Indian market indices and sectors
"""

# Import cert_config first to set SSL environment variables
import cert_config
import yfinance as yf
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import time
import os

class MarketMonitor:
    def __init__(self):
        # Major Indices
        self.indices = {
            'NIFTY 50': '^NSEI',
            'NIFTY 100': '^CNX100',
            'SENSEX': '^BSESN',
            'NIFTY MIDCAP': '^NSEMDCP50',
            'NIFTY SMALLCAP': '^NSESMLCAP'
        }
        
        # Sector Indices
        self.sectors = {
            'NIFTY BANK': '^NSEBANK',
            'NIFTY IT': '^CNXIT',
            'NIFTY PHARMA': '^CNXPHARMA',
            'NIFTY AUTO': '^CNXAUTO',
            'NIFTY FMCG': '^CNXFMCG',
            'NIFTY METAL': '^CNXMETAL',
            'NIFTY REALTY': '^CNXREALTY',
            'NIFTY ENERGY': '^CNXENERGY',
            'NIFTY INFRA': '^CNXINFRA',
            'NIFTY PSU BANK': '^CNXPSUBANK',
            'NIFTY MEDIA': '^CNXMEDIA',
            'NIFTY COMMODITIES': '^CNXCOMMODITY'
        }
        
        # Top Nifty 100 stocks
        self.nifty100_stocks = [
            'RELIANCE.NS', 'TCS.NS', 'HDFCBANK.NS', 'INFY.NS', 'HINDUNILVR.NS',
            'ICICIBANK.NS', 'HDFC.NS', 'KOTAKBANK.NS', 'BHARTIARTL.NS', 'ITC.NS',
            'SBIN.NS', 'LT.NS', 'ASIANPAINT.NS', 'AXISBANK.NS', 'MARUTI.NS',
            'SUNPHARMA.NS', 'TITAN.NS', 'ULTRACEMCO.NS', 'NESTLEIND.NS', 'WIPRO.NS',
            'HCLTECH.NS', 'BAJFINANCE.NS', 'POWERGRID.NS', 'NTPC.NS', 'TECHM.NS'
        ]
    
    def get_market_data(self, symbols, period='1d'):
        """Get current market data for symbols"""
        data = {}
        for name, symbol in symbols.items():
            try:
                ticker = yf.Ticker(symbol)
                hist = ticker.history(period='2d')  # Get 2 days for comparison
                
                if len(hist) >= 2:
                    current_price = hist['Close'].iloc[-1]
                    prev_price = hist['Close'].iloc[-2]
                    change = current_price - prev_price
                    change_pct = (change / prev_price) * 100
                    
                    data[name] = {
                        'symbol': symbol,
                        'price': current_price,
                        'change': change,
                        'change_pct': change_pct,
                        'volume': hist['Volume'].iloc[-1] if 'Volume' in hist else 0
                    }
            except Exception as e:
                data[name] = {'error': str(e)}
        
        return data
    
    def get_top_movers(self, stocks, limit=10):
        """Get top gaining and losing stocks"""
        stock_data = {}
        
        for stock in stocks[:50]:  # Limit to first 50 for speed
            try:
                ticker = yf.Ticker(stock)
                hist = ticker.history(period='2d')
                
                if len(hist) >= 2:
                    current_price = hist['Close'].iloc[-1]
                    prev_price = hist['Close'].iloc[-2]
                    change_pct = ((current_price - prev_price) / prev_price) * 100
                    
                    stock_data[stock.replace('.NS', '')] = {
                        'price': current_price,
                        'change_pct': change_pct,
                        'volume': hist['Volume'].iloc[-1] if 'Volume' in hist else 0
                    }
            except:
                continue
        
        # Sort by change percentage
        sorted_stocks = sorted(stock_data.items(), key=lambda x: x[1]['change_pct'], reverse=True)
        
        gainers = sorted_stocks[:limit]
        losers = sorted_stocks[-limit:]
        
        return gainers, losers
    
    def display_market_status(self):
        """Display market status - alias for display_market_summary"""
        self.display_market_summary()
    
    def display_market_summary(self):
        """Display comprehensive market summary"""
        print("=" * 80)
        print(f"📊 INDIAN MARKET MONITOR - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 80)
        
        # Major Indices
        print("\n🏛️  MAJOR INDICES")
        print("-" * 50)
        indices_data = self.get_market_data(self.indices)
        
        for name, data in indices_data.items():
            if 'error' not in data:
                emoji = "🟢" if data['change_pct'] > 0 else "🔴" if data['change_pct'] < 0 else "⚪"
                print(f"{emoji} {name:<15} {data['price']:>8.2f} "
                      f"{data['change']:>+7.2f} ({data['change_pct']:>+5.2f}%)")
        
        # Sector Performance
        print("\n🏭 SECTOR PERFORMANCE")
        print("-" * 50)
        sectors_data = self.get_market_data(self.sectors)
        
        # Sort sectors by performance
        sector_performance = []
        for name, data in sectors_data.items():
            if 'error' not in data:
                sector_performance.append((name, data['change_pct']))
        
        sector_performance.sort(key=lambda x: x[1], reverse=True)
        
        for name, change_pct in sector_performance:
            emoji = "🟢" if change_pct > 0 else "🔴" if change_pct < 0 else "⚪"
            data = sectors_data[name]
            print(f"{emoji} {name:<18} {data['price']:>8.2f} "
                  f"{data['change']:>+7.2f} ({change_pct:>+5.2f}%)")
        
        # Market Sentiment
        print("\n📈 MARKET SENTIMENT")
        print("-" * 50)
        
        positive_sectors = sum(1 for _, pct in sector_performance if pct > 0)
        total_sectors = len(sector_performance)
        
        if positive_sectors > total_sectors * 0.6:
            sentiment = "🟢 BULLISH"
        elif positive_sectors < total_sectors * 0.4:
            sentiment = "🔴 BEARISH"
        else:
            sentiment = "🟡 NEUTRAL"
        
        print(f"Overall Sentiment: {sentiment}")
        print(f"Sectors Up: {positive_sectors}/{total_sectors}")
        
        # Top Movers
        print("\n🚀 TOP MOVERS (NIFTY 100)")
        print("-" * 50)
        
        try:
            gainers, losers = self.get_top_movers(self.nifty100_stocks, 5)
            
            print("Top Gainers:")
            for stock, data in gainers:
                print(f"🟢 {stock:<12} {data['price']:>8.2f} ({data['change_pct']:>+5.2f}%)")
            
            print("\nTop Losers:")
            for stock, data in losers:
                print(f"🔴 {stock:<12} {data['price']:>8.2f} ({data['change_pct']:>+5.2f}%)")
                
        except Exception as e:
            print(f"❌ Error fetching top movers: {e}")
    
    def get_sector_analysis(self):
        """Detailed sector analysis"""
        sectors_data = self.get_market_data(self.sectors)
        
        analysis = {
            'strongest': None,
            'weakest': None,
            'most_volatile': None,
            'summary': {}
        }
        
        max_gain = -float('inf')
        max_loss = float('inf')
        max_volatility = 0
        
        for name, data in sectors_data.items():
            if 'error' not in data:
                change_pct = data['change_pct']
                
                # Track strongest and weakest
                if change_pct > max_gain:
                    max_gain = change_pct
                    analysis['strongest'] = (name, change_pct)
                
                if change_pct < max_loss:
                    max_loss = change_pct
                    analysis['weakest'] = (name, change_pct)
                
                analysis['summary'][name] = {
                    'change_pct': change_pct,
                    'price': data['price'],
                    'trend': 'UP' if change_pct > 0 else 'DOWN' if change_pct < 0 else 'FLAT'
                }
        
        return analysis
    
    def continuous_monitor(self, interval=300):  # 5 minutes
        """Continuous monitoring with updates"""
        print("🔄 Starting continuous market monitoring...")
        print(f"📅 Update interval: {interval} seconds")
        print("Press Ctrl+C to stop\n")
        
        try:
            while True:
                os.system('clear' if os.name == 'posix' else 'cls')  # Clear screen
                self.display_market_summary()
                
                print(f"\n⏰ Next update in {interval} seconds...")
                time.sleep(interval)
                
        except KeyboardInterrupt:
            print("\n❌ Monitoring stopped by user")
    
    def export_data(self, filename=None):
        """Export current market data to CSV"""
        if filename is None:
            filename = f"market_data_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
        
        # Combine all data
        all_data = {}
        all_data.update(self.get_market_data(self.indices))
        all_data.update(self.get_market_data(self.sectors))
        
        # Convert to DataFrame
        df_data = []
        for name, data in all_data.items():
            if 'error' not in data:
                df_data.append({
                    'Name': name,
                    'Symbol': data['symbol'],
                    'Price': data['price'],
                    'Change': data['change'],
                    'Change%': data['change_pct'],
                    'Volume': data['volume'],
                    'Timestamp': datetime.now()
                })
        
        df = pd.DataFrame(df_data)
        df.to_csv(filename, index=False)
        print(f"📁 Data exported to {filename}")

def main():
    """Main function with menu options"""
    monitor = MarketMonitor()
    
    while True:
        print("\n" + "=" * 50)
        print("📊 INDIAN MARKET MONITOR")
        print("=" * 50)
        print("1. 📈 Current Market Summary")
        print("2. 🏭 Detailed Sector Analysis") 
        print("3. 🔄 Continuous Monitoring")
        print("4. 📁 Export Data to CSV")
        print("5. ❌ Exit")
        
        choice = input("\nSelect option (1-5): ").strip()
        
        if choice == '1':
            monitor.display_market_summary()
            
        elif choice == '2':
            analysis = monitor.get_sector_analysis()
            print("\n🔍 DETAILED SECTOR ANALYSIS")
            print("-" * 40)
            
            if analysis['strongest']:
                print(f"🏆 Strongest Sector: {analysis['strongest'][0]} ({analysis['strongest'][1]:+.2f}%)")
            if analysis['weakest']:
                print(f"📉 Weakest Sector: {analysis['weakest'][0]} ({analysis['weakest'][1]:+.2f}%)")
            
            print("\n📊 All Sectors:")
            for sector, data in analysis['summary'].items():
                trend_emoji = "🟢" if data['trend'] == 'UP' else "🔴" if data['trend'] == 'DOWN' else "⚪"
                print(f"{trend_emoji} {sector}: {data['change_pct']:+.2f}% ({data['trend']})")
                
        elif choice == '3':
            interval = input("Enter update interval in seconds (default 300): ").strip()
            interval = int(interval) if interval.isdigit() else 300
            monitor.continuous_monitor(interval)
            
        elif choice == '4':
            filename = input("Enter filename (press Enter for auto): ").strip()
            filename = filename if filename else None
            monitor.export_data(filename)
            
        elif choice == '5':
            print("👋 Goodbye!")
            break
            
        else:
            print("❌ Invalid option. Please try again.")

if __name__ == "__main__":
    main()
