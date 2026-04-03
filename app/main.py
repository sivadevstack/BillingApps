from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes.users import router as user_router

# ─────────────────────────────────────────────
#  APP INITIALIZATION
# ─────────────────────────────────────────────

app = FastAPI(
    title="My Web App API",
    description="""
## 🚀 User Management REST API

A complete REST API built with **FastAPI** and **PostgreSQL**.

### Features
- ✅ Create, Read, Update, Delete users
- ✅ Secure password hashing with bcrypt
- ✅ Input validation with Pydantic
- ✅ User login verification

### Quick Start
1. Use **POST /api/v1/users** to create a user
2. Use **GET /api/v1/users** to list all users
3. Use **POST /api/v1/users/login** to verify credentials
    """,
    version="1.0.0",
    contact={
        "name": "My Web App",
        "email": "admin@mywebapp.com"
    }
)

# ─────────────────────────────────────────────
#  CORS MIDDLEWARE
#  Allows frontend apps to call this API
# ─────────────────────────────────────────────

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],        # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ─────────────────────────────────────────────
#  ROUTES
# ─────────────────────────────────────────────

app.include_router(user_router, prefix="/api/v1", tags=["Users"])

# ─────────────────────────────────────────────
#  ROOT HEALTH CHECK
# ─────────────────────────────────────────────

@app.get("/", tags=["Health"])
def root():
    return {
        "status": "✅ API is running",
        "docs": "http://localhost:8000/docs",
        "version": "1.0.0"
    }

@app.get("/health", tags=["Health"])
def health_check():
    return {"status": "healthy"}
