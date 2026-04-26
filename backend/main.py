from fastapi import FastAPI
import models
from database import engine, DATABASE_URL
from routes import auth

# Only try to create tables if the database URL is provided
if DATABASE_URL and engine:
    models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="AI Skill Graph API")

# Setup CORS (Cross-Origin Resource Sharing)
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Next.js default port
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)

@app.get("/")
def read_root():
    return {
        "message": "Welcome to the AI Skill Graph API", 
        "database_connected": bool(DATABASE_URL)
    }
