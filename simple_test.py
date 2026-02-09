#!/usr/bin/env python
"""Simplified test - just send a direct HTTP request."""
import requests
import time

# Wait for server
time.sleep(2)

print("Testing /")
try:
    r = requests.get("http://127.0.0.1:8000/", timeout=5)
    print(f"✅ GET / returned {r.status_code}")
except Exception as e:
    print(f"❌ Error: {e}")

print("\nTesting /register")
try:
    r = requests.post(
        "http://127.0.0.1:8000/register",
        data={"username": "test123", "password": "pass123"},
        timeout=5
    )
    print(f"✅ POST /register returned {r.status_code}")
    print(f"Response: {r.text[:100]}")
except Exception as e:
    print(f"❌ Error: {e}")
