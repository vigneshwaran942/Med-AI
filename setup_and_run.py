#!/usr/bin/env python
"""Setup and run Medical Assistant with ChatGPT integration."""
import subprocess
import sys
import os
from pathlib import Path

def main():
    print("=" * 70)
    print("Medical Assistant - ChatGPT Integration Setup")
    print("=" * 70)
    
    # Step 1: Install requirements
    print("\n[1/4] Installing dependencies...")
    try:
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements_clean.txt"], 
                      check=True)
        print("✓ Dependencies installed")
    except subprocess.CalledProcessError as e:
        print(f"✗ Failed to install dependencies: {e}")
        sys.exit(1)
    
    # Step 2: Check for OpenAI API key
    print("\n[2/4] Checking OpenAI API key...")
    api_key = os.environ.get("OPENAI_API_KEY")
    
    if not api_key:
        print("\n⚠ OpenAI API key not found!")
        print("You can set it in two ways:")
        print("\n  Option 1 - Set environment variable:")
        print('    $env:OPENAI_API_KEY = "sk-your-key-here"')
        print("\n  Option 2 - Create .env file in project root:")
        print('    OPENAI_API_KEY=sk-your-key-here')
        
        user_input = input("\nEnter your OpenAI API key (or press Enter to continue without): ").strip()
        if user_input:
            os.environ["OPENAI_API_KEY"] = user_input
            api_key = user_input
    
    if api_key:
        print(f"✓ API key configured (starts with: {api_key[:10]}...)")
    else:
        print("⚠ Running in demo mode (limited responses)")
    
    # Step 3: Update configuration
    print("\n[3/4] Configuring model settings...")
    import json
    config = {
        "mode": "openai" if api_key else "demo",
        "advanced_model": True,
        "fast_response": True,
        "temperature": 0.2,
        "max_tokens": 200
    }
    
    with open("app/model_config.json", "w") as f:
        json.dump(config, f, indent=2)
    print(f"✓ Configuration set to: {config['mode']} mode")
    
    # Step 4: Start server
    print("\n[4/4] Starting Medical Assistant Server...")
    print("-" * 70)
    print("Server running at: http://127.0.0.1:8000")
    print("Chat interface: http://127.0.0.1:8000/chat")
    print("Press Ctrl+C to stop")
    print("-" * 70 + "\n")
    
    try:
        import uvicorn
        from app.main import app
        
        uvicorn.run(
            app,
            host="127.0.0.1",
            port=8000,
            log_level="info",
            access_log=True
        )
    except KeyboardInterrupt:
        print("\n\nServer stopped.")
        sys.exit(0)
    except Exception as e:
        print(f"\n✗ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
