from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

BASE_DIR = Path(__file__).resolve().parent.parent.parent


class Settings(BaseSettings):
    bakong_base_url: str = "https://sit-api-bakong.nbc.gov.kh"
    bakong_api_token: str = ""
    request_timeout: float = 10.0
    bakong_account_id: str = "ratanak_thai@bkrt"
    merchant_name: str = "Pka Kapum"
    merchant_city: str = "Phnom Penh"
    phone_number: str = "0964735981"

    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        extra="ignore",
    )


settings = Settings()