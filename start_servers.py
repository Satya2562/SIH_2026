"""
SIH26165 - All-in-One Launcher for Industrial Safety Intelligence Platform
Starts both FastAPI Backend (port 8000) and Vite React Frontend (port 5173).
"""

import subprocess
import time
import sys
import os

def main():
    print("=" * 70)
    print("  SafeIntel AI — Industrial Safety Intelligence Platform (SIH26165)")
    print("  AI/NLP Engine to Detect Serious Injury & Fatality (SIF) Precursors")
    print("=" * 70)
    print("\n[1/2] Starting FastAPI Backend on http://localhost:8000 ...")
    
    backend_proc = subprocess.Popen(
        [sys.executable, "-m", "uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "8000"],
        cwd=os.path.dirname(os.path.abspath(__file__))
    )
    
    time.sleep(2)
    print("[2/2] Starting React Vite Frontend on http://localhost:5173 ...")
    
    npm_cmd = "npm.cmd" if sys.platform == "win32" else "npm"
    frontend_proc = subprocess.Popen(
        [npm_cmd, "run", "dev"],
        cwd=os.path.join(os.path.dirname(os.path.abspath(__file__)), "frontend")
    )
    
    print("\n" + "=" * 70)
    print("  * WEB DASHBOARD:     http://localhost:5173")
    print("  * FASTAPI SWAGGER:   http://localhost:8000/docs")
    print("  * BACKEND HEALTH:    http://localhost:8000/")
    print("=" * 70)
    print("\nPress Ctrl+C to terminate both servers.\n")
    
    try:
        backend_proc.wait()
        frontend_proc.wait()
    except KeyboardInterrupt:
        print("\nShutting down servers...")
        backend_proc.terminate()
        frontend_proc.terminate()
        print("Shutdown complete.")

if __name__ == "__main__":
    main()
