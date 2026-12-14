from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse

from app.routers import (
    bakong,
    khqr,
    users,
    stripe
)


app = FastAPI(
    title="User Management API",
    version="1.0.0"
)

BASE_DIR = Path(__file__).resolve().parent


# User Management
app.include_router(
    users.router,
    prefix="/users",
    tags=["Users"]
)


# Existing Payment Integrations
app.include_router(bakong.router)
app.include_router(khqr.router)


# Stripe Payment & 3D Secure
app.include_router(stripe.router)


@app.get("/")
def home():
    return {
        "message": "Welcome to User API"
    }


# Stripe Payment Demo Frontend
@app.get(
    "/payment-demo",
    include_in_schema=False
)
def payment_demo():

    return FileResponse(
        BASE_DIR / "static" / "index.html"
    )