#!/usr/bin/env python3
"""Test the chat endpoint directly."""
import sys
import os

# Add project root to path
sys.path.insert(0, r'C:\Users\hp\Desktop\medical')

# Test without API key (demo mode)
from models.interface import answer_text

print("=" * 60)
print("Testing Chat Response (Demo Mode)")
print("=" * 60)

test_questions = [
    "What is fever?",
    "How to treat anxiety?",
    "What causes high blood pressure?",
]

for question in test_questions:
    print(f"\n❓ Question: {question}")
    try:
        response = answer_text(question)
        print(f"✅ Response: {response[:200]}...")
    except Exception as e:
        print(f"❌ Error: {str(e)}")

print("\n" + "=" * 60)
print("Done!")
print("=" * 60)
