from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from motor.motor_asyncio import AsyncIOMotorClient
from contextlib import asynccontextmanager
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Database configuration
MONGO_URL = os.environ.get('MONGO_URL', 'mongodb://localhost:27017')
DATABASE_NAME = "snapp_db"

# Global database client
db_client = None
db = None

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    global db_client, db
    db_client = AsyncIOMotorClient(MONGO_URL)
    db = db_client[DATABASE_NAME]
    print("✅ Connected to MongoDB")
    yield
    # Shutdown
    db_client.close()
    print("❌ Disconnected from MongoDB")

# Create FastAPI app
app = FastAPI(
    title="Snapp Taxi API",
    description="Backend API for Snapp Online Taxi Platform",
    version="1.0.0",
    lifespan=lifespan
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Security
security = HTTPBearer()

# Database dependency
async def get_database():
    return db

# Health check
@app.get("/api/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "Snapp Taxi API",
        "version": "1.0.0"
    }

# Import and include routers
from Controllers.auth_controller import router as auth_router
from Controllers.Passenger.passenger_controller import router as passenger_router
from Controllers.Driver.driver_controller import router as driver_router
from Controllers.Admin.admin_controller import router as admin_router

app.include_router(auth_router)
app.include_router(passenger_router)
app.include_router(driver_router)
app.include_router(admin_router)

# Root endpoint
@app.get("/api")
async def root():
    return {
        "message": "Welcome to Snapp Taxi API",
        "docs": "/docs",
        "version": "1.0.0",
        "endpoints": {
            "auth": "/api/auth",
            "passenger": "/api/passenger",
            "driver": "/api/driver",
            "admin": "/api/admin"
        }
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
