from typing import Any, Literal
from pydantic import BaseModel, Field


class CheckByMd5Request(BaseModel):
    md5: str = Field(..., min_length=32, max_length=32)


class CheckByHashRequest(BaseModel):
    hash: str = Field(..., min_length=1)


class CheckByShortHashRequest(BaseModel):
    hash: str = Field(..., min_length=8, max_length=8)
    amount: float = Field(..., gt=0)
    currency: Literal["KHR", "USD"]


class RenewTokenRequest(BaseModel):
    email: str = Field(..., min_length=3)


class BakongTransactionResult(BaseModel):
    is_paid: bool
    response_code: Any = None
    response_message: Any = None
    data: dict[str, Any] | None = None
    raw: dict[str, Any]