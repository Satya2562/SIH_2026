"""
SIH26165 - Launch FastAPI Backend Service
"""

import uvicorn

if __name__ == "__main__":
    print("=================================================================")
    print("SafeIntel AI: AI/NLP Industrial Safety Intelligence Engine")
    print("API Documentation: http://localhost:8000/docs")
    print("API Endpoint:      http://localhost:8000/api")
    print("=================================================================")
    uvicorn.run("backend.main:app", host="0.0.0.0", port=8000, reload=True)
