#!/usr/bin/env python3
"""
ICICI API Configuration Setup
"""
import os
import getpass

def setup_icici_credentials():
    """Setup ICICI API credentials"""
    print("🏦 ICICI Direct API Configuration")
    print("=" * 40)
    
    # Get credentials
    api_key = input("Enter ICICI API Key: ").strip()
    api_secret = getpass.getpass("Enter ICICI API Secret: ").strip()
    user_id = input("Enter ICICI User ID: ").strip()
    password = getpass.getpass("Enter ICICI Password: ").strip()
    
    # Create .env file
    env_content = f"""# ICICI Direct API Configuration
ICICI_API_KEY={api_key}
ICICI_API_SECRET={api_secret}
ICICI_USER_ID={user_id}
ICICI_PASSWORD={password}
"""
    
    with open('.env', 'w') as f:
        f.write(env_content)
    
    # Create shell export commands
    export_commands = f"""# Add these to your ~/.bashrc or ~/.zshrc
export ICICI_API_KEY="{api_key}"
export ICICI_API_SECRET="{api_secret}"
export ICICI_USER_ID="{user_id}"
export ICICI_PASSWORD="{password}"
"""
    
    with open('icici_exports.sh', 'w') as f:
        f.write(export_commands)
    
    print("\n✅ Configuration saved!")
    print("📁 Files created:")
    print("  - .env (for python-dotenv)")
    print("  - icici_exports.sh (for shell)")
    print("\n🔧 To use:")
    print("  1. Source the exports: source icici_exports.sh")
    print("  2. Or add to your shell profile")

if __name__ == "__main__":
    setup_icici_credentials()
