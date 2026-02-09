#!/usr/bin/env python
"""Simple quick test for a few medical conditions."""

import requests
import time

# Give server time to start
time.sleep(3)

questions = [
    "What is asthma?",
    "Tell me about arthritis",
    "I have back pain",
    "What is depression?",
    "I feel nauseous",
]

for q in questions:
    try:
        r = requests.post("http://127.0.0.1:8000/chat/text", data={"question": q}, timeout=5)
        if r.status_code == 200:
            text = r.json()["reply"]
            print(f"\n✓ {q}")
            print(f"  {text[:150]}...")
        else:
            print(f"\n✗ {q} - Status {r.status_code}")
    except Exception as e:
        print(f"\n✗ {q} - Error: {str(e)[:50]}")
