from typing import Literal
from pydantic import BaseModel, Field


class GenerateKHQRRequest(BaseModel):
    amount: float = Field(..., gt=0, examples=[0.05])
    currency: Literal["USD", "KHR"] = Field(default="USD")
    bill_number: str = Field(..., min_length=1, examples=["INV-2026-001"])
    store_label: str = Field(default="Main Store")
    terminal_label: str = Field(default="POS-01")
    expire_minutes: int = Field(default=5, ge=1, le=60)


class GenerateKHQRResponse(BaseModel):
    bakong_account_id: str
    merchant_name: str
    bill_number: str
    amount: float
    currency: Literal["USD", "KHR"]
    qr_string: str
    md5: str
    qr_image: str