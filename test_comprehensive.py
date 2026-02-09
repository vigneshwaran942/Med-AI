#!/usr/bin/env python
"""Test comprehensive medical knowledge base with various questions."""

import requests
import json

BASE_URL = "http://127.0.0.1:8000"

test_questions = [
    # Original conditions (should find exact match)
    "What is fever?",
    "I have diabetes, what should I do?",
    "How do I manage anxiety?",
    "I have a bad headache",
    
    # New conditions (should find in expanded database)
    "What is asthma?",
    "I have arthritis pain",
    "How to treat eczema?",
    "What causes depression?",
    "I have high blood pressure",
    
    # Category-based questions (should use smart fallback)
    "I have back pain",
    "How to treat chest pain?",
    "What causes shortness of breath?",
    "I feel nauseous",
    "Can't sleep well",
    "Feeling very stressed",
    "I have a rash on my arm",
    "How to lose weight?",
    "What is arthritis?",
    "I'm experiencing muscle cramps",
]

print("=" * 60)
print("COMPREHENSIVE MEDICAL KNOWLEDGE BASE TEST")
print("=" * 60)

for i, question in enumerate(test_questions, 1):
    print(f"\n[TEST {i}] Question: {question}")
    print("-" * 50)
    
    try:
        response = requests.post(
            f"{BASE_URL}/chat/text",
            data={"question": question},
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            reply = data.get("reply", "No response")
            
            # Show first 300 chars
            preview = reply[:300] if len(reply) > 300 else reply
            print(f"✅ Response:\n{preview}...\n" if len(reply) > 300 else f"✅ Response:\n{reply}\n")
        else:
            print(f"❌ Status {response.status_code}: {response.text}")
    except Exception as e:
        print(f"❌ Error: {str(e)}")

print("\n" + "=" * 60)
print("TEST COMPLETE")
print("=" * 60)
