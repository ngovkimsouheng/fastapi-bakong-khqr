import os

from dotenv import load_dotenv
from fastapi import APIRouter, HTTPException, Request

from app.clients.stripe_client import stripe as stripe_sdk

from app.schemas.stripe import (
    PaymentIntentRequest,
    PaymentIntentResponse,
    PaymentStatusResponse,
    ConfirmPaymentResponse
)

from app.services import stripe_service


load_dotenv()

router = APIRouter(
    prefix="/api/payments/stripe",
    tags=["Stripe Payment"]
)

WEBHOOK_SECRET = os.getenv("STRIPE_WEBHOOK_SECRET")


# 1. Get Stripe Publishable Key
@router.get("/config")
def get_stripe_config():

    publishable_key = os.getenv(
        "STRIPE_PUBLISHABLE_KEY"
    )

    if not publishable_key:
        raise HTTPException(
            status_code=500,
            detail="Stripe publishable key is not configured"
        )

    return {
        "publishable_key": publishable_key
    }


# 2. Create PaymentIntent
@router.post(
    "/create",
    response_model=PaymentIntentResponse
)
def create_payment(request: PaymentIntentRequest):

    try:
        return stripe_service.create_payment_intent(
            amount=request.amount,
            currency=request.currency
        )

    except stripe_sdk.StripeError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


# 3. Create and Confirm PaymentIntent
@router.post(
    "/create-and-confirm",
    response_model=ConfirmPaymentResponse
)
def create_and_confirm_payment_endpoint(
    request: PaymentIntentRequest
):

    try:
        return stripe_service.create_and_confirm_payment(
            amount=request.amount,
            currency=request.currency
        )

    except stripe_sdk.StripeError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


# 4. Stripe Webhook
@router.post("/webhook")
async def stripe_webhook(request: Request):

    payload = await request.body()

    signature = request.headers.get(
        "stripe-signature"
    )

    if not WEBHOOK_SECRET or not signature:
        raise HTTPException(
            status_code=400,
            detail="Webhook configuration or signature missing"
        )

    try:
        event = stripe_sdk.Webhook.construct_event(
            payload,
            signature,
            WEBHOOK_SECRET
        )

    except ValueError:
        raise HTTPException(
            status_code=400,
            detail="Invalid payload"
        )

    except stripe_sdk.SignatureVerificationError:
        raise HTTPException(
            status_code=400,
            detail="Invalid webhook signature"
        )

    # Payment successful
    if event["type"] == "payment_intent.succeeded":

        payment_intent = event["data"]["object"]

        print("Payment Successful!")
        print("Payment ID:", payment_intent["id"])

    # Payment failed
    elif event["type"] == "payment_intent.payment_failed":

        payment_intent = event["data"]["object"]

        print("Payment Failed!")
        print("Payment ID:", payment_intent["id"])

    return {
        "received": True
    }


# 5. Retrieve Payment Status
@router.get(
    "/{payment_intent_id}",
    response_model=PaymentStatusResponse
)
def get_payment_status(payment_intent_id: str):

    try:
        return stripe_service.retrieve_payment_intent(
            payment_intent_id
        )

    except stripe_sdk.StripeError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )