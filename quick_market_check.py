#!/usr/bin/env python3
"""
Quick Market Check - Fast overview of Indian markets
"""

import yfinance as yf
from datetime import datetime

def quick_market_check():
    """Quick market overview"""
    
    # Key indices and sectors
    symbols = {
        # Major Indices
        'NIFTY 50': '^NSEI',
        'NIFTY 100': '^CNX100', 
        'SENSEX': '^BSESN',
        
        # Key Sectors
        'BANK': '^NSEBANK',
        'IT': '^CNXIT',
        'AUTO': '^CNXAUTO',
        'PHARMA': '^CNXPHARMA',
        'FMCG': '^CNXFMCG',
        'METAL': '^CNXMETAL'
    }
    
    print(f"🚀 QUICK MARKET CHECK - {datetime.now().strftime('%H:%M:%S')}")
    print("=" * 45)
    
    up_count = 0
    down_count = 0
    
    for name, symbol in symbols.items():
        try:
            ticker = yf.Ticker(symbol)
            data = ticker.history(period='2d')
            
            if len(data) >= 2:
                current = data['Close'].iloc[-1]
                previous = data['Close'].iloc[-2]
                change_pct = ((current - previous) / previous) * 100
                
                if change_pct > 0:
                    emoji = "🟢"
                    up_count += 1
                elif change_pct < 0:
                    emoji = "🔴" 
                    down_count += 1
                else:
                    emoji = "⚪"
                
                print(f"{emoji} {name:<10} {current:>8.1f} ({change_pct:>+5.2f}%)")
                
        except:
            print(f"❌ {name:<10} Error fetching data")
    
    # Market sentiment
    total = up_count + down_count
    if total > 0:
        up_ratio = up_count / total
        if up_ratio > 0.6:
            sentiment = "🟢 BULLISH"
        elif up_ratio < 0.4:
            sentiment = "🔴 BEARISH"
        else:
            sentiment = "🟡 NEUTRAL"
        
        print("-" * 45)
        print(f"Market Sentiment: {sentiment}")
        print(f"Up: {up_count} | Down: {down_count}")

if __name__ == "__main__":
    quick_market_check()
