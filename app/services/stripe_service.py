from app.clients.stripe_client import stripe


# 1. Create PaymentIntent
def create_payment_intent(
    amount: int,
    currency: str
):
    payment_intent = stripe.PaymentIntent.create(
        amount=amount,
        currency=currency.lower(),
        metadata={
            "purpose": "FastAPI Stripe Payment Demo"
        }
    )

    return {
        "payment_intent_id": payment_intent.id,
        "client_secret": payment_intent.client_secret,
        "status": payment_intent.status
    }


# 2. Create and Confirm PaymentIntent
def create_and_confirm_payment(
    amount: int,
    currency: str
):
    payment_intent = stripe.PaymentIntent.create(
        amount=amount,
        currency=currency.lower(),
        payment_method="pm_card_visa",
        confirm=True,
        metadata={
            "purpose": "FastAPI Swagger Payment Demo"
        }
    )

    return {
        "payment_intent_id": payment_intent.id,
        "status": payment_intent.status
    }


# 3. Retrieve PaymentIntent
def retrieve_payment_intent(
    payment_intent_id: str
):
    payment_intent = stripe.PaymentIntent.retrieve(
        payment_intent_id
    )

    return {
        "payment_intent_id": payment_intent.id,
        "status": payment_intent.status
    }