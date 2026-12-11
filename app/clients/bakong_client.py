from typing import Any
import httpx
from ..core.config import settings


class BakongApiClient:
    def __init__(self) -> None:
        self._base_url = settings.bakong_base_url.rstrip("/")
        self._token = settings.bakong_api_token
        self._timeout = settings.request_timeout

    @property
    def base_url(self) -> str:
        return self._base_url

    def headers(self) -> dict[str, str]:
        return {
            "Authorization": f"Bearer {self._token}",
            "Content-Type": "application/json",
            "Accept": "application/json",
        }

    def post(self, path: str, payload: dict[str, Any]) -> dict[str, Any]:
        url = f"{self._base_url}{path}"
        with httpx.Client(timeout=self._timeout) as client:
            response = client.post(url, json=payload, headers=self.headers())
            response.raise_for_status()
            return response.json()

    def renew_token(self, email: str) -> dict[str, Any]:
        result = self.post("/v1/renew_token", {"email": email})
        new_token = (result.get("data") or {}).get("token")
        if new_token:
            self._token = new_token
        return result

    def check_transaction_by_md5(self, md5: str) -> dict[str, Any]:
        return self.post("/v1/check_transaction_by_md5", {"md5": md5})

    def check_transaction_by_hash(self, instruction_hash: str) -> dict[str, Any]:
        return self.post("/v1/check_transaction_by_hash", {"hash": instruction_hash})

    def check_transaction_by_short_hash(
        self, short_hash: str, amount: float, currency: str
    ) -> dict[str, Any]:
        return self.post(
            "/v1/check_transaction_by_short_hash",
            {"hash": short_hash, "amount": amount, "currency": currency},
        )


bakong_api_client = BakongApiClient()   