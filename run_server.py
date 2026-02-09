#!/usr/bin/env python
"""Medical Assistant Server - Production Ready."""
import sys
import os

if __name__ == "__main__":
    print("=" * 60)
    print("Medical Assistant Server - Advanced Mode")
    print("=" * 60)
    print("Starting server at http://127.0.0.1:8000")
    print("Press Ctrl+C to stop\n")
    
    try:
        import uvicorn
        from app.main import app
        
        # Run with specific config
        uvicorn.run(
            app,
            host="127.0.0.1",
            port=8000,
            log_level="info",
            access_log=True
        )
    except KeyboardInterrupt:
        print("\nServer stopped.")
        sys.exit(0)
    except Exception as e:
        print(f"\nError starting server: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
