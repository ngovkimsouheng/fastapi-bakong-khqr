import base64
import time
from io import BytesIO
from typing import Any

import qrcode
from bakong_khqr import KHQR

from app.core.config import settings
from app.schemas.khqr import GenerateKHQRRequest
from app.clients.bakong_client import BakongApiClient, bakong_api_client


class KHQRService:
    def __init__(self, api_client: BakongApiClient) -> None:
        self._api_client = api_client
        self._khqr = KHQR(settings.bakong_api_token)
        self._account_id = settings.bakong_account_id
        self._merchant_name = settings.merchant_name
        self._merchant_city = settings.merchant_city
        self._phone_number = settings.phone_number

    @staticmethod
    def _to_qr_base64(qr_string: str) -> str:
        img = qrcode.make(qr_string)
        buffer = BytesIO()
        img.save(buffer, format="PNG")
        encoded = base64.b64encode(buffer.getvalue()).decode("utf-8")
        return f"data:image/png;base64,{encoded}"

    def generate_khqr(self, payload: GenerateKHQRRequest) -> dict[str, Any]:
        qr_result = self._khqr.create_qr(
            amount=payload.amount,
            account_id=self._account_id,
            merchant_name=self._merchant_name,
            merchant_city=self._merchant_city,
            currency=payload.currency,
            store_label=payload.store_label,
            phone_number=self._phone_number,
            bill_number=payload.bill_number,
            terminal_label=payload.terminal_label,
            static=False,
            expiration=payload.expire_minutes,
        )

        if isinstance(qr_result, dict):
            qr_string = (
                qr_result.get("data", {}).get("qr")
                or qr_result.get("qr")
                or str(qr_result)
            )
        else:
            qr_string = (
                getattr(qr_result, "qr", None)
                or getattr(getattr(qr_result, "data", None), "qr", None)
                or str(qr_result)
            )

        md5_hash = self._khqr.generate_md5(qr_string)
        qr_image = self._to_qr_base64(qr_string)

        return {
            "bakong_account_id": self._account_id,
            "merchant_name": self._merchant_name,
            "bill_number": payload.bill_number,
            "amount": payload.amount,
            "currency": payload.currency,
            "qr_string": qr_string,
            "md5": md5_hash,
            "qr_image": qr_image,
        }


khqr_service = KHQRService(api_client=bakong_api_client)