#!/usr/bin/env python3
"""
Simple launcher for the trading system dashboard
"""
import subprocess
import sys
import os

def main():
    """Launch the Streamlit dashboard"""
    dashboard_path = os.path.join(os.path.dirname(__file__), "dashboard.py")
    
    try:
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", dashboard_path,
            "--server.port", "8501",
            "--server.address", "localhost"
        ])
    except KeyboardInterrupt:
        print("\nDashboard stopped.")
    except Exception as e:
        print(f"Error starting dashboard: {e}")

if __name__ == "__main__":
    main()
