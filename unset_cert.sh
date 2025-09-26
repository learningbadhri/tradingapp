#!/bin/bash
# Disable Zscaler certificate usage
export USE_ZSCALER_CERT=false
echo "✓ Using default SSL certificates"
echo "Run: source venv/bin/activate && streamlit run dashboard_simple.py"
