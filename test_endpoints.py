#!/usr/bin/env python
"""Test script that connects to running server."""
import requests
import base64
import json
import sys

BASE_URL = "http://127.0.0.1:8000"

print("=" * 70)
print("ADVANCED MEDICAL ASSISTANT - QUICK RESPONSE TEST")
print("=" * 70)

# Test 1: Homepage
print("\n[1] Testing homepage...")
try:
    r = requests.get(f"{BASE_URL}/", timeout=10)
    if r.status_code == 200:
        print("    OK - Home page loaded")
    else:
        print(f"    ERROR - Status {r.status_code}")
except Exception as e:
    print(f"    ERROR - {e}")

# Test 2: Admin status
print("\n[2] Testing /admin/model-status...")
try:
    r = requests.get(f"{BASE_URL}/admin/model-status", timeout=10)
    if r.status_code == 200:
        status = r.json()
        print(f"    OK - Model Status: {json.dumps(status, indent=2)}")
    else:
        print(f"    ERROR - Status {r.status_code}")
except Exception as e:
    print(f"    ERROR - {e}")

# Test 3: Register user
print("\n[3] Testing /register endpoint...")
try:
    r = requests.post(
        f"{BASE_URL}/register",
        data={"username": "demouser123", "password": "demo123"},
        timeout=10
    )
    if r.status_code in [200, 400]:
        print(f"    OK - Status {r.status_code}")
    else:
        print(f"    ERROR - Status {r.status_code}")
except Exception as e:
    print(f"    ERROR - {e}")

# Test 4: Chat endpoint
print("\n[4] Testing /chat/text (anonymous)...")
try:
    r = requests.post(
        f"{BASE_URL}/chat/text",
        data={"question": "What is diabetes?"},
        timeout=15
    )
    if r.status_code == 200:
        reply = r.json().get("reply", "No reply")
        print(f"    OK - Response received")
        print(f"    Reply preview: {reply[:100]}...")
    else:
        print(f"    ERROR - Status {r.status_code}")
except Exception as e:
    print(f"    ERROR - {e}")

print("\n" + "=" * 70)
print("TEST COMPLETE")
print("=" * 70)
