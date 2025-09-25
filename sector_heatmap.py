#!/usr/bin/env python3
"""
Sector Heatmap - Visual representation of sector performance
"""

import yfinance as yf
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from datetime import datetime

def create_sector_heatmap():
    """Create visual heatmap of sector performance"""
    
    sectors = {
        'BANK': '^NSEBANK',
        'IT': '^CNXIT', 
        'PHARMA': '^CNXPHARMA',
        'AUTO': '^CNXAUTO',
        'FMCG': '^CNXFMCG',
        'METAL': '^CNXMETAL',
        'REALTY': '^CNXREALTY',
        'ENERGY': '^CNXENERGY',
        'INFRA': '^CNXINFRA',
        'MEDIA': '^CNXMEDIA'
    }
    
    # Get performance data
    performance_data = {}
    
    for sector, symbol in sectors.items():
        try:
            ticker = yf.Ticker(symbol)
            
            # Get different timeframes
            data_1d = ticker.history(period='2d')
            data_1w = ticker.history(period='1wk') 
            data_1m = ticker.history(period='1mo')
            
            if len(data_1d) >= 2:
                # 1 Day performance
                day_change = ((data_1d['Close'].iloc[-1] - data_1d['Close'].iloc[-2]) / 
                             data_1d['Close'].iloc[-2]) * 100
                
                # 1 Week performance  
                week_change = ((data_1w['Close'].iloc[-1] - data_1w['Close'].iloc[0]) / 
                              data_1w['Close'].iloc[0]) * 100 if len(data_1w) > 1 else 0
                
                # 1 Month performance
                month_change = ((data_1m['Close'].iloc[-1] - data_1m['Close'].iloc[0]) / 
                               data_1m['Close'].iloc[0]) * 100 if len(data_1m) > 1 else 0
                
                performance_data[sector] = {
                    '1D': day_change,
                    '1W': week_change, 
                    '1M': month_change
                }
                
        except Exception as e:
            print(f"Error fetching {sector}: {e}")
            performance_data[sector] = {'1D': 0, '1W': 0, '1M': 0}
    
    # Create DataFrame for heatmap
    df = pd.DataFrame(performance_data).T
    
    # Create heatmap
    plt.figure(figsize=(10, 8))
    
    # Custom colormap (red for negative, green for positive)
    colors = ['red', 'white', 'green']
    n_bins = 100
    cmap = sns.blend_palette(colors, n_colors=n_bins, as_cmap=True)
    
    # Create heatmap
    sns.heatmap(df, 
                annot=True, 
                fmt='.2f',
                cmap=cmap,
                center=0,
                cbar_kws={'label': 'Performance (%)'},
                linewidths=0.5)
    
    plt.title(f'Indian Sector Performance Heatmap\n{datetime.now().strftime("%Y-%m-%d %H:%M")}', 
              fontsize=16, fontweight='bold')
    plt.xlabel('Time Period', fontsize=12)
    plt.ylabel('Sectors', fontsize=12)
    plt.tight_layout()
    
    # Save plot
    filename = f"sector_heatmap_{datetime.now().strftime('%Y%m%d_%H%M')}.png"
    plt.savefig(filename, dpi=300, bbox_inches='tight')
    print(f"📊 Heatmap saved as {filename}")
    
    # Show plot
    plt.show()
    
    # Print summary
    print("\n📈 SECTOR PERFORMANCE SUMMARY")
    print("=" * 40)
    
    # Best and worst performers
    day_performance = df['1D'].sort_values(ascending=False)
    
    print("🏆 Today's Best Performers:")
    for sector in day_performance.head(3).index:
        print(f"   🟢 {sector}: {day_performance[sector]:+.2f}%")
    
    print("\n📉 Today's Worst Performers:")
    for sector in day_performance.tail(3).index:
        print(f"   🔴 {sector}: {day_performance[sector]:+.2f}%")
    
    return df

def text_heatmap():
    """Create text-based heatmap for terminals without GUI"""
    
    sectors = {
        'BANK': '^NSEBANK', 'IT': '^CNXIT', 'PHARMA': '^CNXPHARMA',
        'AUTO': '^CNXAUTO', 'FMCG': '^CNXFMCG', 'METAL': '^CNXMETAL',
        'REALTY': '^CNXREALTY', 'ENERGY': '^CNXENERGY'
    }
    
    print("📊 SECTOR PERFORMANCE HEATMAP")
    print("=" * 50)
    print(f"{'SECTOR':<10} {'1D %':<8} {'Trend':<6} {'Status'}")
    print("-" * 50)
    
    for sector, symbol in sectors.items():
        try:
            ticker = yf.Ticker(symbol)
            data = ticker.history(period='2d')
            
            if len(data) >= 2:
                change_pct = ((data['Close'].iloc[-1] - data['Close'].iloc[-2]) / 
                             data['Close'].iloc[-2]) * 100
                
                # Visual indicators
                if change_pct > 1:
                    trend = "🟢🟢"
                    status = "Strong Up"
                elif change_pct > 0:
                    trend = "🟢"
                    status = "Up"
                elif change_pct < -1:
                    trend = "🔴🔴"
                    status = "Strong Down"
                elif change_pct < 0:
                    trend = "🔴"
                    status = "Down"
                else:
                    trend = "⚪"
                    status = "Flat"
                
                print(f"{sector:<10} {change_pct:>+6.2f} {trend:<6} {status}")
                
        except:
            print(f"{sector:<10} {'ERROR':<8} {'❌':<6} {'No Data'}")

if __name__ == "__main__":
    try:
        # Try GUI heatmap first
        create_sector_heatmap()
    except ImportError:
        print("📊 Matplotlib not available, showing text heatmap...")
        text_heatmap()
    except Exception as e:
        print(f"❌ GUI Error: {e}")
        print("📊 Showing text heatmap instead...")
        text_heatmap()
