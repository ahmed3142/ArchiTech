# /backend/app/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1.api import api_router as api_router_v1 # <-- IMPORT

app = FastAPI(
    title="ArchiTECH API",
    version="0.1.0"
)

origins = [
    "http://localhost:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"status": "ArchiTECH API is running!"}

# --- ADD THIS LINE ---
# This includes all routes from /api/v1/api.py
app.include_router(api_router_v1, prefix="/api/v1")