#!/usr/bin/env python3
"""Verify medical assistant system setup and diagnose issues."""

import os
import sys
import subprocess

def check_api_key():
    """Check OpenAI API key configuration."""
    print("\n📋 OPENAI_API_KEY CHECK:")
    print("-" * 50)
    
    key = os.environ.get("OPENAI_API_KEY")
    
    if not key:
        print("❌ OPENAI_API_KEY is NOT SET")
        print("\n🔧 To fix:\n")
        print("1. Get key from: https://platform.openai.com/account/api-keys")
        print("2. In PowerShell, run:")
        print("   $env:OPENAI_API_KEY = 'sk-your-actual-key-here'")
        print("3. Verify by running:")
        print("   Write-Output $env:OPENAI_API_KEY")
        print("4. Restart the server")
        return False
    
    if not key.startswith("sk-"):
        print(f"❌ INVALID KEY FORMAT: {key[:10]}...")
        print("   Key should start with 'sk-'")
        print("\n🔧 To fix:")
        print("1. Get correct key from: https://platform.openai.com/account/api-keys")
        print("2. Clear old key: $env:OPENAI_API_KEY = ''")
        print("3. Set new key: $env:OPENAI_API_KEY = 'sk-your-key'")
        return False
    
    print(f"✅ OPENAI_API_KEY is SET")
    print(f"   Key prefix: {key[:20]}...")
    print("   ✓ Starts with 'sk-' (correct format)")
    return True

def check_packages():
    """Check required Python packages."""
    print("\n📦 REQUIRED PACKAGES CHECK:")
    print("-" * 50)
    
    packages = {
        "fastapi": "Web framework",
        "httpx": "HTTP client",
        "opencv-python": "Image processing",
        "numpy": "Array operations",
        "pillow": "Image format conversion",
        "pdf2image": "PDF to image",
        "PyPDF2": "PDF text extraction",
        "python-dotenv": "Environment variables",
        "openai": "OpenAI API client"
    }
    
    all_good = True
    for pkg, desc in packages.items():
        try:
            __import__(pkg.replace("-", "_"))
            print(f"✅ {pkg:20} - {desc}")
        except ImportError:
            print(f"❌ {pkg:20} - {desc} [MISSING]")
            all_good = False
    
    if not all_good:
        print("\n🔧 To install missing packages:")
        print("   pip install -r requirements_clean.txt")
    
    return all_good

def check_server():
    """Check if server is running."""
    print("\n🌐 SERVER STATUS CHECK:")
    print("-" * 50)
    
    import socket
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    result = sock.connect_ex(('127.0.0.1', 8000))
    sock.close()
    
    if result == 0:
        print("✅ Server is running on http://localhost:8000")
        return True
    else:
        print("❌ Server is NOT running on port 8000")
        print("\n🔧 To start server:")
        print("   python run_server.py")
        print("   or")
        print("   python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000")
        return False

def check_opencv():
    """Check OpenCV installation and capabilities."""
    print("\n🎥 OPENCV CHECK:")
    print("-" * 50)
    
    try:
        import cv2
        print(f"✅ OpenCV installed: {cv2.__version__}")
        
        # Check for image decoding support
        try:
            import numpy as np
            test_data = np.zeros((100, 100, 3), dtype=np.uint8)
            print("   ✓ Can create image arrays")
        except Exception as e:
            print(f"   ⚠️ Array operations issue: {e}")
        
        return True
    except ImportError:
        print("❌ OpenCV not installed")
        print("\n🔧 To install:")
        print("   pip install opencv-python")
        return False

def test_openai_connection():
    """Test connection to OpenAI API."""
    print("\n🔌 OPENAI API CONNECTION TEST:")
    print("-" * 50)
    
    key = os.environ.get("OPENAI_API_KEY")
    if not key or not key.startswith("sk-"):
        print("⏭️  Skipping (no valid API key set)")
        return False
    
    try:
        import httpx
        
        headers = {
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json"
        }
        
        test_prompt = {
            "model": "gpt-3.5-turbo",
            "messages": [{"role": "user", "content": "Respond with just 'OK'"}],
            "max_tokens": 10
        }
        
        with httpx.Client(timeout=10.0) as client:
            response = client.post(
                "https://api.openai.com/v1/chat/completions",
                headers=headers,
                json=test_prompt
            )
        
        if response.status_code == 200:
            print("✅ Connected to OpenAI API successfully")
            data = response.json()
            reply = data["choices"][0]["message"]["content"]
            print(f"   Response: '{reply}'")
            return True
        elif response.status_code == 401:
            print("❌ Authentication failed (invalid API key)")
            return False
        elif response.status_code == 429:
            print("⚠️  Rate limited (too many requests)")
            return True  # API is working, just rate limited
        else:
            print(f"❌ Connection failed (HTTP {response.status_code})")
            print(f"   Response: {response.text[:200]}")
            return False
            
    except Exception as e:
        print(f"❌ Connection error: {str(e)}")
        print("\n🔧 Check:")
        print("   1. Internet connection")
        print("   2. Firewall settings")
        print("   3. API key validity")
        return False

def main():
    """Run all checks."""
    print("\n" + "=" * 60)
    print("   MEDICAL ASSISTANT SYSTEM VERIFICATION")
    print("=" * 60)
    
    checks = {
        "API Key": check_api_key(),
        "Packages": check_packages(),
        "OpenCV": check_opencv(),
        "Server": check_server(),
        "OpenAI Connection": test_openai_connection()
    }
    
    print("\n" + "=" * 60)
    print("   SUMMARY")
    print("=" * 60)
    
    for check, passed in checks.items():
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{check:30} {status}")
    
    all_passed = all(checks.values())
    
    print("\n" + "=" * 60)
    if all_passed:
        print("✅ System is ready! Start server and test chat.")
    else:
        print("⚠️  Some checks failed. Fix issues above and try again.")
    print("=" * 60 + "\n")
    
    return 0 if all_passed else 1

if __name__ == "__main__":
    sys.exit(main())
