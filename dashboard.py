import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta
import sys
import os

# Add current directory to path for imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from quick_market_check import quick_market_check
from sector_heatmap import create_sector_heatmap
from market_monitor import MarketMonitor
from complete_trading_model import CompleteTradingModel

st.set_page_config(page_title="Trading System Dashboard", layout="wide")

def main():
    st.title("🚀 Trading System Dashboard")
    
    # Sidebar for navigation
    st.sidebar.title("Navigation")
    page = st.sidebar.selectbox("Select Page", 
                               ["Market Overview", "Sector Analysis", "Trading Signals", "Portfolio Monitor"])
    
    if page == "Market Overview":
        market_overview()
    elif page == "Sector Analysis":
        sector_analysis()
    elif page == "Trading Signals":
        trading_signals()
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
                    # Capture output from quick_market_check function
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
        symbols = st.text_input("Enter symbols (comma-separated)", "AAPL,GOOGL,MSFT")
        if st.button("Monitor Symbols"):
            with st.spinner("Monitoring..."):
                try:
                    monitor = MarketMonitor()
                    symbol_list = [s.strip() for s in symbols.split(",")]
                    results = monitor.monitor_symbols(symbol_list)
                    
                    df = pd.DataFrame(results).T
                    st.dataframe(df)
                except Exception as e:
                    st.error(f"Error: {str(e)}")

def sector_analysis():
    st.header("🏭 Sector Analysis")
    
    if st.button("Generate Sector Heatmap"):
        with st.spinner("Generating heatmap..."):
            try:
                # Call the function and display the plot
                fig = create_sector_heatmap()
                if fig:
                    st.pyplot(fig)
                else:
                    st.info("Heatmap generated - check console output")
            except Exception as e:
                st.error(f"Error: {str(e)}")

def trading_signals():
    st.header("📈 Trading Signals")
    
    col1, col2 = st.columns(2)
    
    with col1:
        symbol = st.text_input("Symbol", "AAPL")
        period = st.selectbox("Period", ["1mo", "3mo", "6mo", "1y"])
    
    with col2:
        risk_level = st.slider("Risk Level", 0.01, 0.1, 0.02)
        
    if st.button("Generate Trading Signal"):
        with st.spinner("Analyzing..."):
            try:
                model = CompleteTradingModel()
                signal = model.generate_signal(symbol, period)
                
                st.subheader(f"Signal for {symbol}")
                
                # Display signal
                if signal['action'] == 'BUY':
                    st.success(f"🟢 {signal['action']}")
                elif signal['action'] == 'SELL':
                    st.error(f"🔴 {signal['action']}")
                else:
                    st.warning(f"🟡 {signal['action']}")
                
                st.write(f"Confidence: {signal['confidence']:.2%}")
                st.write(f"Expected Return: {signal['expected_return']:.2%}")
                
                # Display metrics
                st.subheader("Technical Indicators")
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.metric("RSI", f"{signal['rsi']:.2f}")
                with col2:
                    st.metric("MACD", f"{signal['macd']:.4f}")
                with col3:
                    st.metric("Price", f"${signal['current_price']:.2f}")
                    
            except Exception as e:
                st.error(f"Error: {str(e)}")

def portfolio_monitor():
    st.header("💼 Portfolio Monitor")
    
    st.info("Portfolio monitoring functionality - integrate with your broker API")
    
    # Placeholder for portfolio data
    portfolio_data = {
        'Symbol': ['AAPL', 'GOOGL', 'MSFT', 'TSLA'],
        'Shares': [10, 5, 15, 8],
        'Current Price': [150.25, 2800.50, 330.75, 250.00],
        'Total Value': [1502.50, 14002.50, 4961.25, 2000.00],
        'P&L': ['+5.2%', '-2.1%', '+8.3%', '+12.5%']
    }
    
    df = pd.DataFrame(portfolio_data)
    st.dataframe(df, use_container_width=True)
    
    # Portfolio summary
    total_value = df['Total Value'].sum()
    st.metric("Total Portfolio Value", f"${total_value:,.2f}")

if __name__ == "__main__":
    main()
