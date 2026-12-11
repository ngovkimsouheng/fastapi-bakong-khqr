from typing import NoReturn
import httpx
from fastapi import APIRouter, HTTPException, status
from ..schemas.bakong import (
    BakongTransactionResult,
    CheckByHashRequest,
    CheckByMd5Request,
    CheckByShortHashRequest,
    RenewTokenRequest,
)
from ..services.bakong_service import bakong_api_service

router = APIRouter(
    prefix="/api/bakong/transactions",
    tags=["2.3 Bakong API Integration"],
)


def _handle_api_error(exc: Exception) -> NoReturn:
    if isinstance(exc, httpx.HTTPStatusError):
        raise HTTPException(
            status_code=exc.response.status_code,
            detail=f"Bakong API error: {exc.response.text}",
        )
    if isinstance(exc, httpx.RequestError):
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail=f"Cannot reach Bakong API: {exc}",
        )
    raise HTTPException(
        status_code=status.HTTP_400_BAD_REQUEST,
        detail=str(exc),
    )


@router.post("/renew-token")
def renew_token(payload: RenewTokenRequest):
    try:
        return bakong_api_service.renew_token(payload.email)
    except Exception as exc:
        _handle_api_error(exc)


@router.post("/check-md5", response_model=BakongTransactionResult)
def check_by_md5(payload: CheckByMd5Request):
    try:
        return bakong_api_service.verify_by_md5(payload.md5)
    except Exception as exc:
        _handle_api_error(exc)


@router.post("/check-hash", response_model=BakongTransactionResult)
def check_by_hash(payload: CheckByHashRequest):
    try:
        return bakong_api_service.verify_by_hash(payload.hash)
    except Exception as exc:
        _handle_api_error(exc)


@router.post("/check-short-hash", response_model=BakongTransactionResult)
def check_by_short_hash(payload: CheckByShortHashRequest):
    try:
        return bakong_api_service.verify_by_short_hash(
            payload.hash, payload.amount, payload.currency
        )
    except Exception as exc:
        _handle_api_error(exc)