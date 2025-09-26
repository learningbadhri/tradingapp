#!/usr/bin/env python3
"""Test script to verify Zscaler certificate configuration"""

from cert_config import session
import os

def test_certificate():
    """Test if certificate is properly configured"""
    cert_path = '/Users/badhrinath.srinivasan/Downloads/ZscalerRootCerts-Feb2025/ZscalerRootCertificate-2048-SHA256-Feb2025.crt'
    
    print("Certificate Configuration Test")
    print("=" * 40)
    
    # Check if certificate file exists
    if os.path.exists(cert_path):
        print(f"✓ Certificate file found: {cert_path}")
    else:
        print(f"✗ Certificate file not found: {cert_path}")
        return False
    
    # Test HTTPS connection
    try:
        response = session.get('https://httpbin.org/get', timeout=10)
        if response.status_code == 200:
            print("✓ HTTPS connection successful")
            return True
        else:
            print(f"✗ HTTPS connection failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Connection error: {e}")
        return False

if __name__ == "__main__":
    success = test_certificate()
    exit(0 if success else 1)
