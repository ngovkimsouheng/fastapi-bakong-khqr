from pydantic import BaseModel, Field


class PaymentIntentRequest(BaseModel):
    amount: int = Field(
        gt=0,
        description="Amount in the smallest currency unit"
    )

    currency: str = Field(
        default="usd",
        min_length=3,
        max_length=3
    )


class PaymentIntentResponse(BaseModel):
    payment_intent_id: str
    client_secret: str
    status: str


class PaymentStatusResponse(BaseModel):
    payment_intent_id: str
    status: str


class ConfirmPaymentResponse(BaseModel):
    payment_intent_id: str
    status: str