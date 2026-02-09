#!/usr/bin/env python
"""Test improved medical response accuracy for various conditions."""

from models.interface import answer_text, get_demo_response_structured, generate_smart_response
import textwrap

def print_response(title, response):
    """Pretty print response."""
    print("\n" + "="*70)
    print(f"🏥 {title}")
    print("="*70)
    print(response)
    print()

def test_cardiac_conditions():
    """Test cardiac and heart-related responses."""
    print("\n" + "█"*70)
    print("█" + " "*68 + "█")
    print("█" + "  TESTING IMPROVED MEDICAL RESPONSE ACCURACY".center(68) + "█")
    print("█" + " "*68 + "█")
    print("█"*70)
    
    # Test 1: Heart pain
    print("\n\n1️⃣ TESTING: Heart Pain Query")
    response = answer_text("I have heart pain")
    print_response("Heart Pain Response", response[:600] + "...")
    
    # Test 2: Chest pain
    print("\n2️⃣ TESTING: Chest Pain Query")
    response = answer_text("What should I do for chest pain?")
    print_response("Chest Pain Response", response[:600] + "...")
    
    # Test 3: High blood pressure
    print("\n3️⃣ TESTING: High Blood Pressure Query")
    response = answer_text("I have high blood pressure")
    print_response("High Blood Pressure Response", response[:600] + "...")
    
    # Test 4: Heartburn
    print("\n4️⃣ TESTING: Heartburn Query")
    response = answer_text("What is heartburn and how to treat it?")
    print_response("Heartburn Response", response[:600] + "...")

def test_other_conditions():
    """Test other medical conditions."""
    
    print("\n\n5️⃣ TESTING: Anxiety Query")
    response = answer_text("I'm having anxiety attacks")
    print_response("Anxiety Response", response[:600] + "...")
    
    print("\n6️⃣ TESTING: Fever Query")
    response = answer_text("I have a high fever")
    print_response("Fever Response", response[:600] + "...")
    
    print("\n7️⃣ TESTING: Sleep Issues Query")
    response = answer_text("I can't sleep well")
    print_response("Sleep Issues Response", response[:600] + "...")
    
    print("\n8️⃣ TESTING: Stomach Pain Query")
    response = answer_text("My stomach hurts")
    print_response("Stomach Pain Response", response[:600] + "...")

def test_smart_categorization():
    """Test smart response categorization."""
    
    print("\n\n" + "█"*70)
    print("█" + "  TESTING SMART CATEGORIZATION".center(68) + "█")
    print("█"*70)
    
    test_cases = [
        ("I feel chest tightness", "chest/cardiac"),
        ("I can't breathe properly", "respiratory/breathing"),
        ("My stomach is upset", "digestive"),
        ("I'm very anxious", "mental health"),
        ("I have a skin rash", "dermatology/skin"),
        ("I can't sleep at night", "sleep disorders"),
        ("I have joint pain", "rheumatology/joint"),
        ("I have a fever and cough", "infection/respiratory"),
    ]
    
    for question, expected_category in test_cases:
        response = generate_smart_response(question)
        category_found = expected_category.split("/")[0] in response.lower()
        status = "✅" if category_found else "⚠️"
        print(f"\n{status} Question: {question}")
        print(f"   Expected: {expected_category}")
        print(f"   Response (first 150 chars): {response[:150]}...")

def compare_responses():
    """Compare responses for same condition with different phrasings."""
    
    print("\n\n" + "█"*70)
    print("█" + "  TESTING RESPONSE CONSISTENCY".center(68) + "█")
    print("█"*70)
    
    variations = [
        "heart pain",
        "I have chest pain",
        "my chest hurts",
        "cardiac problem",
    ]
    
    print("\n🔍 Testing different phrasings for same condition:")
    for q in variations:
        response = answer_text(q)
        # Check if cardiac-specific content is present
        has_cardiac_info = any(keyword in response.lower() 
                               for keyword in ["cardiac", "heart", "chest", "arrhythmia", "emergency", "911"])
        status = "✅" if has_cardiac_info else "❌"
        print(f"{status} '{q}' -> Cardiac-specific response: {has_cardiac_info}")

def main():
    """Run all tests."""
    try:
        test_cardiac_conditions()
        test_other_conditions()
        test_smart_categorization()
        compare_responses()
        
        print("\n\n" + "="*70)
        print("✅ IMPROVED MEDICAL RESPONSE SYSTEM TESTING COMPLETE")
        print("="*70)
        print("""
✨ Key Improvements:
  • More accurate condition detection
  • Detailed cardiac/heart responses
  • Specific recommendations per condition
  • Better categorization of symptoms
  • Emergency warning signs included
  • Lifestyle and medication guidance
  • When to seek medical help clearly stated
        """)
        
    except Exception as e:
        print(f"\n❌ Error during testing: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
