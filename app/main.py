from fastapi import FastAPI
from app.database import Base, engine
from app.routes import router as auth_router

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="User Authentication API", version="1.0.0")

# Include routes
app.include_router(auth_router)

@app.get("/")
def read_root():
    return {"message": "Welcome to User Authentication API"}
