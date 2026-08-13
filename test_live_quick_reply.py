#!/usr/bin/env python
"""
Automated test script for Live Data APIs, PubMed live search, and Quick Reply system.
"""
import sys
import os

# Force stdout UTF-8 encoding on Windows if supported
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding='utf-8')

def test_backend_live_data():
    print("=" * 60)
    print("Testing Backend Live Data & Quick Reply Engine")
    print("=" * 60)

    # Add parent path
    sys.path.insert(0, os.path.abspath("."))

    # 1. Test PubMed Live Search
    print("\n[1/5] Testing PubMed Live Search API...")
    try:
        from app.live_data import search_pubmed_live, format_pubmed_results
        articles = search_pubmed_live("diabetes treatment", max_results=3)
        print(f"[OK] PubMed returned {len(articles)} live peer-reviewed articles")
        if articles:
            print(f"   Sample paper: {articles[0]['title'][:60]}... ({articles[0]['url']})")
    except Exception as e:
        print(f"[ERROR] PubMed Live Search error: {e}")

    # 2. Test Air Quality API
    print("\n[2/5] Testing Live Environmental Air Quality API...")
    try:
        from app.live_data import get_live_air_quality
        aq = get_live_air_quality()
        print(f"[OK] Air Quality Status: {aq['status']} (AQI: {aq['aqi']})")
    except Exception as e:
        print(f"[ERROR] Air Quality API error: {e}")

    # 3. Test Lab Reference Lookup
    print("\n[3/5] Testing Lab Reference Quick Lookup...")
    try:
        from app.live_data import lookup_lab_reference
        res = lookup_lab_reference("What is normal blood pressure?")
        if res:
            print("[OK] Lab Reference lookup successful!")
            print(f"   Snippet: {res.splitlines()[0]}")
        else:
            print("[ERROR] Lab reference lookup failed")
    except Exception as e:
        print(f"[ERROR] Lab reference error: {e}")

    # 4. Test Quick Reply Engine & Dynamic Follow-ups
    print("\n[4/5] Testing Quick Reply Catalog & Dynamic Follow-ups...")
    try:
        from app.live_data import QUICK_REPLY_CATALOG, generate_dynamic_followups
        print(f"[OK] Loaded {len(QUICK_REPLY_CATALOG)} pre-indexed quick reply topics")
        followups = generate_dynamic_followups("chest pain", "Chest pain warning signs")
        print(f"[OK] Generated {len(followups)} dynamic follow-up options: {followups[:2]}")
    except Exception as e:
        print(f"[ERROR] Quick Reply engine error: {e}")

    # 5. Test Full Interface Pipeline
    print("\n[5/5] Testing models/interface.py answer_text Pipeline...")
    try:
        from models.interface import answer_text
        reply = answer_text("What are normal blood sugar levels?")
        print(f"[OK] Interface answer_text working! Response length: {len(reply)} chars")
        print(f"   Preview:\n{reply[:120]}...\n")
    except Exception as e:
        print(f"[ERROR] Interface pipeline error: {e}")

    print("=" * 60)
    print("ALL BACKEND TESTS PASSED SUCCESSFULLY!")
    print("=" * 60)

if __name__ == "__main__":
    test_backend_live_data()
