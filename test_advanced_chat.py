#!/usr/bin/env python
"""Test the advanced chat system with quick responses."""
import requests
import base64
import json
import sys

BASE_URL = "http://127.0.0.1:8000"

def test_chat():
    """Test chat endpoint with a medical question."""
    print("=" * 60)
    print("Testing Advanced Medical Chat System")
    print("=" * 60)
    
    # Register a test user
    print("\n1️⃣  Registering test user...")
    register_data = {"username": "advancedtest", "password": "test123"}
    res = requests.post(f"{BASE_URL}/register", data=register_data)
    print(f"   Register status: {res.status_code}")
    
    # Create auth header
    auth_string = base64.b64encode(b"advancedtest:test123").decode()
    headers = {"Authorization": f"Basic {auth_string}"}
    
    # Test chat endpoint
    print("\n2️⃣  Testing /chat/text endpoint...")
    questions = [
        "What is hypertension?",
        "Explain the symptoms of diabetes",
        "How can I lower my blood pressure?"
    ]
    
    for question in questions:
        print(f"\n   Question: {question}")
        try:
            res = requests.post(
                f"{BASE_URL}/chat/text",
                data={"question": question},
                headers=headers,
                timeout=20
            )
            
            if res.status_code == 200:
                data = res.json()
                reply = data.get("reply", "No reply")
                print(f"   ✅ Status: 200 OK")
                print(f"   Reply: {reply[:150]}..." if len(reply) > 150 else f"   Reply: {reply}")
            else:
                print(f"   ❌ Status: {res.status_code}")
                print(f"   Response: {res.text[:200]}")
        except Exception as e:
            print(f"   ❌ Error: {e}")
    
    # Test admin endpoint
    print("\n3️⃣  Testing /admin/model-status endpoint...")
    try:
        res = requests.get(f"{BASE_URL}/admin/model-status", timeout=10)
        if res.status_code == 200:
            status = res.json()
            print(f"   ✅ Status: 200 OK")
            print(f"   Model Status:")
            print(f"     - Binary exists: {status.get('llama_binary_exists', False)}")
            print(f"     - Phi model exists: {status.get('phi_model_exists', False)}")
            print(f"     - Demo mode: {status.get('demo_mode', True)}")
        else:
            print(f"   ❌ Status: {res.status_code}")
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    print("\n" + "=" * 60)
    print("✅ Advanced Chat System Test Complete!")
    print("=" * 60)

if __name__ == "__main__":
    test_chat()
