"""
run.py
─────────────────────────────────────────────
Starts the FastAPI server locally.

Usage:
    python run.py
"""

import uvicorn
import os
from dotenv import load_dotenv

load_dotenv()

if __name__ == "__main__":
    host = os.getenv("APP_HOST", "0.0.0.0")
    port = int(os.getenv("APP_PORT", 8000))
    env  = os.getenv("APP_ENV", "development")

    print(f"""
╔══════════════════════════════════════════════╗
║         My Web App API  —  v1.0.0           ║
╠══════════════════════════════════════════════╣
║  Environment : {env:<29}║
║  Running on  : http://localhost:{port:<13}║
║  Swagger UI  : http://localhost:{port}/docs    ║
║  Health Check: http://localhost:{port}/health  ║
╚══════════════════════════════════════════════╝
    """)

    uvicorn.run(
        "app.main:app",
        host=host,
        port=port,
        reload=(env == "development")   # Auto-reload only in dev mode
    )
