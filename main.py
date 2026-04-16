from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
from contextlib import asynccontextmanager
from app.api.endpoints import router
from app.db.database import init_db

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Starting MediScan API ...")
    init_db()  # Initialize the SQLite database
    yield
    print("Shutting down MediScan API ...")

app = FastAPI(title="MediScan Backend API", lifespan=lifespan)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # For development. In production, restrict this.
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include the endpoints router
app.include_router(router)

@app.get("/")
def read_root():
    return {"message": "Welcome to MediScan API"}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)