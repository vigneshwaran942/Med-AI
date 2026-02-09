#!/usr/bin/env python
"""Quick test of improved medical response API"""
import httpx
import time
import json

# Give server time to start
time.sleep(2)

# Test queries
test_queries = [
    "I have heart pain",
    "What should I do about chest pain?",
    "I have high blood pressure",
    "I'm very anxious",
    "I can't sleep"
]

print("\n" + "="*70)
print("TESTING IMPROVED MEDICAL RESPONSE API")
print("="*70 + "\n")

for i, query in enumerate(test_queries, 1):
    try:
        print(f"Query {i}: {query}")
        print("-" * 70)
        response = httpx.post(
            "http://127.0.0.1:8000/chat/text",
            json={"question": query},
            timeout=10
        )
        if response.status_code == 200:
            result = response.json()
            print(result["response"][:500])
            print("\n✅ Success\n")
        else:
            print(f"❌ Error: {response.status_code}\n")
    except Exception as e:
        print(f"❌ Error: {e}\n")

print("="*70)
print("API TESTING COMPLETE")
print("="*70)
