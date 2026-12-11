from fastapi import FastAPI
from app.routers import bakong, khqr, users

app = FastAPI(
    title="User Management API",
    version="1.0.0",
)

app.include_router(
    users.router,
    prefix="/users",
    tags=["Users"],
)

app.include_router(bakong.router)
app.include_router(khqr.router)


@app.get("/")
def home():
    return {"message": "Welcome to User API"}