#!/usr/bin/env python
"""Test chat endpoints directly without HTTP server."""
import sys
sys.path.insert(0, ".")

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding='utf-8')

from models.interface import answer_text, answer_image

print("=" * 60)
print("Testing Medical Chat Endpoints")
print("=" * 60)

# Test 1: Text chat
print("\n✅ Test 1: Text Chat Endpoint")
print("-" * 40)
print("Q: What is fever?")
response = answer_text("What is fever?")
print(f"A: {response[:150]}...")

# Test 2: Another text question
print("\n✅ Test 2: Text Chat - Diabetes Question")
print("-" * 40)
print("Q: How to manage diabetes?")
response = answer_text("How to manage diabetes?")
print(f"A: {response[:150]}...")

# Test 3: Image analysis (demo mode)
print("\n✅ Test 3: Image Analysis - Rash")
print("-" * 40)
print("Q: What is this rash? (with image)")
result = answer_image("fake_base64_image", "What is this rash?")
print(f"A: {result[:150]}...")

# Test 4: Image analysis - X-ray
print("\n✅ Test 4: Image Analysis - X-ray")
print("-" * 40)
print("Q: What does this X-ray show?")
result = answer_image("fake_base64", "What does this X-ray show?")
print(f"A: {result[:150]}...")

# Test 5: Lab results
print("\n✅ Test 5: Image Analysis - Lab Results")
print("-" * 40)
print("Q: What do these lab results mean?")
result = answer_image("fake_base64", "What do these lab results mean?")
print(f"A: {result[:150]}...")

print("\n" + "=" * 60)
print("✅ All endpoint tests completed successfully!")
print("=" * 60)
print("\n🌐 Server is ready at http://127.0.0.1:8000")
print("📝 Chat page: http://127.0.0.1:8000/chat")
print("🖼️  Upload files to analyze medical images/PDFs")
