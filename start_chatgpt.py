#!/usr/bin/env python
"""Quick start Medical Assistant - ChatGPT Ready."""
import os
import sys

# Set default mode to OpenAI (ChatGPT)
os.environ.setdefault("MODEL_MODE", "openai")

if __name__ == "__main__":
    print("\n" + "=" * 70)
    print("🏥 Medical Assistant - ChatGPT Powered")
    print("=" * 70)
    print("\n✓ Starting server...")
    print("  URL: http://127.0.0.1:8000")
    print("  Chat: http://127.0.0.1:8000/chat")
    print("\n⚠ Make sure you have OPENAI_API_KEY set!")
    print("  Set it with: $env:OPENAI_API_KEY = 'sk-your-key'")
    print("\nPress Ctrl+C to stop\n")
    
    try:
        import uvicorn
        from app.main import app
        
        uvicorn.run(app, host="127.0.0.1", port=8000, log_level="info")
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)
