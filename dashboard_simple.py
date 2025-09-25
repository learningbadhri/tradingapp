import streamlit as st
import pandas as pd
import yfinance as yf
from datetime import datetime, timedelta
import sys
import os

# Add current directory to path for imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from quick_market_check import quick_market_check
from sector_heatmap import create_sector_heatmap
from market_monitor import MarketMonitor

st.set_page_config(page_title="Trading System Dashboard", layout="wide")

def main():
    st.title("🚀 Trading System Dashboard")
    
    # Sidebar for navigation
    st.sidebar.title("Navigation")
    page = st.sidebar.selectbox("Select Page", 
                               ["Market Overview", "Sector Analysis", "Simple Signals", "Portfolio Monitor"])
    
    if page == "Market Overview":
        market_overview()
    elif page == "Sector Analysis":
        sector_analysis()
    elif page == "Simple Signals":
        simple_signals()
    elif page == "Portfolio Monitor":
        portfolio_monitor()

def market_overview():
    st.header("📊 Market Overview")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Quick Market Check")
        if st.button("Run Market Check"):
            with st.spinner("Analyzing market..."):
                try:
                    import io
                    import contextlib
                    
                    f = io.StringIO()
                    with contextlib.redirect_stdout(f):
                        quick_market_check()
                    output = f.getvalue()
                    
                    st.text(output)
                except Exception as e:
                    st.error(f"Error: {str(e)}")
    
    with col2:
        st.subheader("Market Monitor")
        if st.button("Monitor Indian Markets"):
            with st.spinner("Monitoring..."):
                try:
                    monitor = MarketMonitor()
                    # Use the monitor's display method
                    import io
                    import contextlib
                    
                    f = io.StringIO()
                    with contextlib.redirect_stdout(f):
                        monitor.display_market_status()
                    output = f.getvalue()
                    
                    st.text(output)
                except Exception as e:
                    st.error(f"Error: {str(e)}")

def sector_analysis():
    st.header("🏭 Sector Analysis")
    
    if st.button("Generate Sector Heatmap"):
        with st.spinner("Generating heatmap..."):
            try:
                import io
                import contextlib
                
                f = io.StringIO()
                with contextlib.redirect_stdout(f):
                    create_sector_heatmap()
                output = f.getvalue()
                
                st.text(output)
                st.info("Heatmap generated - check the matplotlib window or console output")
            except Exception as e:
                st.error(f"Error: {str(e)}")

def simple_signals():
    st.header("📈 Simple Trading Signals")
    
    symbol = st.text_input("Symbol", "AAPL")
    
    if st.button("Get Simple Signal"):
        with st.spinner("Analyzing..."):
            try:
                ticker = yf.Ticker(symbol)
                data = ticker.history(period="1mo")
                
                if len(data) > 0:
                    current_price = data['Close'].iloc[-1]
                    sma_20 = data['Close'].rolling(20).mean().iloc[-1]
                    sma_50 = data['Close'].rolling(50).mean().iloc[-1] if len(data) >= 50 else None
                    
                    # Simple signal logic
                    if sma_50 and current_price > sma_20 > sma_50:
                        signal = "BUY"
                        color = "success"
                    elif sma_50 and current_price < sma_20 < sma_50:
                        signal = "SELL"
                        color = "error"
                    else:
                        signal = "HOLD"
                        color = "warning"
                    
                    st.subheader(f"Signal for {symbol}")
                    
                    if color == "success":
                        st.success(f"🟢 {signal}")
                    elif color == "error":
                        st.error(f"🔴 {signal}")
                    else:
                        st.warning(f"🟡 {signal}")
                    
                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        st.metric("Current Price", f"${current_price:.2f}")
                    with col2:
                        st.metric("SMA 20", f"${sma_20:.2f}")
                    with col3:
                        if sma_50:
                            st.metric("SMA 50", f"${sma_50:.2f}")
                        else:
                            st.metric("SMA 50", "N/A")
                            
                else:
                    st.error("No data found for symbol")
                    
            except Exception as e:
                st.error(f"Error: {str(e)}")

def portfolio_monitor():
    st.header("💼 Portfolio Monitor")
    
    st.info("Portfolio monitoring functionality - integrate with your ICICI broker API")
    
    # Display ICICI configuration status
    from broker_config import BrokerConfig
    config = BrokerConfig()
    
    st.subheader("ICICI Configuration Status")
    
    col1, col2 = st.columns(2)
    
    with col1:
        api_key_status = "✅ Configured" if config.ICICI_API_KEY else "❌ Missing"
        st.write(f"API Key: {api_key_status}")
        
        user_id_status = "✅ Configured" if config.ICICI_USER_ID else "❌ Missing"
        st.write(f"User ID: {user_id_status}")
    
    with col2:
        api_secret_status = "✅ Configured" if config.ICICI_API_SECRET else "❌ Missing"
        st.write(f"API Secret: {api_secret_status}")
        
        password_status = "✅ Configured" if config.ICICI_PASSWORD else "❌ Missing"
        st.write(f"Password: {password_status}")
    
    # Placeholder portfolio data
    st.subheader("Sample Portfolio")
    portfolio_data = {
        'Symbol': ['RELIANCE.NS', 'TCS.NS', 'INFY.NS', 'HDFCBANK.NS'],
        'Shares': [10, 5, 15, 8],
        'Current Price': [2500.25, 3800.50, 1330.75, 1650.00],
        'Total Value': [25002.50, 19002.50, 19961.25, 13200.00],
        'P&L': ['+5.2%', '-2.1%', '+8.3%', '+12.5%']
    }
    
    df = pd.DataFrame(portfolio_data)
    st.dataframe(df, use_container_width=True)
    
    total_value = df['Total Value'].sum()
    st.metric("Total Portfolio Value", f"₹{total_value:,.2f}")

if __name__ == "__main__":
    main()
