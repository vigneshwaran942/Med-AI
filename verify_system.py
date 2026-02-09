#!/usr/bin/env python
"""
Standalone verification of the Advanced Medical Assistant.
This can be run while the server is running in a separate terminal.
"""

import requests
import json
import base64
import time
from datetime import datetime

BASE_URL = "http://127.0.0.1:8000"

def print_header(text):
    print("\n" + "=" * 70)
    print(f"  {text}")
    print("=" * 70)

def test_homepage():
    """Test that homepage loads."""
    try:
        r = requests.get(f"{BASE_URL}/", timeout=5)
        if r.status_code == 200 and len(r.text) > 100:
            return True, "Homepage loaded successfully"
        return False, f"Status {r.status_code}"
    except Exception as e:
        return False, str(e)

def test_admin_status():
    """Test admin status endpoint."""
    try:
        r = requests.get(f"{BASE_URL}/admin/model-status", timeout=5)
        if r.status_code == 200:
            data = r.json()
            info = (
                f"Binary: {data.get('llama_binary_exists', False)}, "
                f"Phi Model: {data.get('phi_model_exists', False)}, "
                f"Demo Mode: {data.get('demo_mode', True)}"
            )
            return True, info
        return False, f"Status {r.status_code}"
    except Exception as e:
        return False, str(e)

def test_register():
    """Test user registration."""
    try:
        timestamp = int(time.time())
        username = f"test{timestamp}"
        password = "testpass123"
        
        r = requests.post(
            f"{BASE_URL}/register",
            data={"username": username, "password": password},
            timeout=5
        )
        
        # 200 = registered, 400 = user exists
        if r.status_code in [200, 400]:
            return True, f"User registration OK (status {r.status_code})"
        return False, f"Status {r.status_code}"
    except Exception as e:
        return False, str(e)

def test_chat_anonymous():
    """Test chat without authentication."""
    try:
        start = time.time()
        r = requests.post(
            f"{BASE_URL}/chat/text",
            data={"question": "What is hypertension?"},
            timeout=30
        )
        elapsed = round(time.time() - start, 2)
        
        if r.status_code == 200:
            reply = r.json().get("reply", "")
            if reply and len(reply) > 10:
                preview = reply[:60] + "..." if len(reply) > 60 else reply
                return True, f"Reply received in {elapsed}s: {preview}"
            return False, "Empty reply"
        return False, f"Status {r.status_code}"
    except requests.Timeout:
        return False, "Request timeout (>30s)"
    except Exception as e:
        return False, str(e)

def test_chat_authenticated():
    """Test chat with authentication."""
    try:
        # Create auth token
        auth_string = base64.b64encode(b"testuser:testpass").decode()
        headers = {"Authorization": f"Basic {auth_string}"}
        
        start = time.time()
        r = requests.post(
            f"{BASE_URL}/chat/text",
            data={"question": "What is diabetes?"},
            headers=headers,
            timeout=30
        )
        elapsed = round(time.time() - start, 2)
        
        if r.status_code == 200:
            reply = r.json().get("reply", "")
            if reply and len(reply) > 10:
                preview = reply[:60] + "..." if len(reply) > 60 else reply
                return True, f"Reply received in {elapsed}s: {preview}"
            return False, "Empty reply"
        return False, f"Status {r.status_code}"
    except requests.Timeout:
        return False, "Request timeout (>30s)"
    except Exception as e:
        return False, str(e)

def test_admin_page():
    """Test admin page loads."""
    try:
        r = requests.get(f"{BASE_URL}/admin", timeout=5)
        if r.status_code == 200 and len(r.text) > 100:
            return True, "Admin page loaded"
        return False, f"Status {r.status_code}"
    except Exception as e:
        return False, str(e)

def run_all_tests():
    """Run all tests."""
    print_header("ADVANCED MEDICAL ASSISTANT - VERIFICATION")
    print(f"\nTimestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"Server URL: {BASE_URL}\n")
    
    tests = [
        ("Homepage", test_homepage),
        ("Admin Status Endpoint", test_admin_status),
        ("User Registration", test_register),
        ("Chat (Anonymous)", test_chat_anonymous),
        ("Chat (Authenticated)", test_chat_authenticated),
        ("Admin Page", test_admin_page),
    ]
    
    results = []
    passed = 0
    failed = 0
    
    for name, test_func in tests:
        print(f"Testing {name}... ", end="", flush=True)
        success, message = test_func()
        
        if success:
            print(f"PASS")
            print(f"  └─ {message}")
            passed += 1
        else:
            print(f"FAIL")
            print(f"  └─ {message}")
            failed += 1
        
        results.append((name, success, message))
    
    # Summary
    print_header("TEST SUMMARY")
    print(f"Passed: {passed}/{len(tests)}")
    print(f"Failed: {failed}/{len(tests)}")
    print(f"Success Rate: {(passed/len(tests)*100):.0f}%\n")
    
    if failed == 0:
        print("✓ All tests passed! Server is working correctly.")
    else:
        print("✗ Some tests failed. Check server logs for details.")
    
    print_header("NEXT STEPS")
    print("""
1. Visit http://127.0.0.1:8000 in your browser
2. Register or login with a test account
3. Try asking a medical question
4. Check /admin for model status

For faster responses, set your OpenAI API key:
  $env:OPENAI_API_KEY = "sk-YOUR-KEY"

See ADVANCED_SETUP.md for full documentation.
    """)

if __name__ == "__main__":
    try:
        run_all_tests()
    except KeyboardInterrupt:
        print("\n\nVerification cancelled.")
    except Exception as e:
        print(f"\nFatal error: {e}")
        import traceback
        traceback.print_exc()
