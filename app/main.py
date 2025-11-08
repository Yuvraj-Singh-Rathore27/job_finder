from fastapi import FastAPI
from app.api.user.views import router as user_router
from app.db.db import Base, engine

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="User API")

app.include_router(user_router)

@app.get("/")
def root():
    return {"message": "Welcome to FastAPI User API"}
