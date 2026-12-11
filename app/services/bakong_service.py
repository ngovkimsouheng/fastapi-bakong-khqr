from typing import Any
from ..clients.bakong_client import BakongApiClient, bakong_api_client


class BakongApiService:
    def __init__(self, client: BakongApiClient) -> None:
        self._client = client

    @staticmethod
    def _normalize_result(raw: dict[str, Any]) -> dict[str, Any]:
        code = raw.get("responseCode")
        is_paid = code == 0 and raw.get("data") is not None
        return {
            "is_paid": is_paid,
            "response_code": code,
            "response_message": raw.get("responseMessage"),
            "data": raw.get("data"),
            "raw": raw,
        }

    def renew_token(self, email: str) -> dict[str, Any]:
        return self._client.renew_token(email)

    def verify_by_md5(self, md5: str) -> dict[str, Any]:
        raw = self._client.check_transaction_by_md5(md5)
        return self._normalize_result(raw)

    def verify_by_hash(self, instruction_hash: str) -> dict[str, Any]:
        raw = self._client.check_transaction_by_hash(instruction_hash)
        return self._normalize_result(raw)

    def verify_by_short_hash(
        self, short_hash: str, amount: float, currency: str
    ) -> dict[str, Any]:
        raw = self._client.check_transaction_by_short_hash(short_hash, amount, currency)
        return self._normalize_result(raw)


bakong_api_service = BakongApiService(client=bakong_api_client)