from fastapi import APIRouter, HTTPException, status

from app.schemas.khqr import GenerateKHQRRequest, GenerateKHQRResponse
from app.services.khqr_service import khqr_service

router = APIRouter(prefix="/api/bakong/khqr", tags=["2.4 Generate KHQR"])


@router.post(
    "/generate",
    response_model=GenerateKHQRResponse,
    status_code=status.HTTP_201_CREATED,
)
def generate_khqr_endpoint(payload: GenerateKHQRRequest):
    try:
        return khqr_service.generate_khqr(payload)
    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Cannot generate KHQR: {exc}",
        )