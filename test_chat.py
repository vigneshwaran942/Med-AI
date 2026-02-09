#!/usr/bin/env python
"""Test the chat functionality."""
import sys
import os

# Test 1: Check if server is running
print("=" * 60)
print("Testing Medical Assistant Chat")
print("=" * 60)

try:
    import httpx
    response = httpx.get("http://127.0.0.1:8000/", timeout=2)
    print("✓ Server is running")
except Exception as e:
    print(f"✗ Server not running: {e}")
    print("\nTo start server, run:")
    print("  python start_chatgpt.py")
    sys.exit(1)

# Test 2: Test chat endpoint
print("\nTesting chat endpoint...")
try:
    formdata = {"question": "What is a fever?"}
    response = httpx.post("http://127.0.0.1:8000/chat/text", data=formdata, timeout=15)
    
    if response.status_code == 200:
        data = response.json()
        print(f"✓ Chat working!")
        print(f"  Response: {data.get('reply', 'No response')[:100]}...")
    else:
        print(f"✗ Server returned: {response.status_code}")
        print(f"  Response: {response.text[:100]}")
except Exception as e:
    print(f"✗ Chat error: {e}")
    print("\nMake sure OPENAI_API_KEY is set:")
    print('  $env:OPENAI_API_KEY = "sk-your-key"')

print("\n" + "=" * 60)
print("Visit: http://127.0.0.1:8000/chat")
print("=" * 60)
