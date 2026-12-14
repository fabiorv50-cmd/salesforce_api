import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    SF_DOMAIN: str = os.getenv("SF_DOMAIN", "").strip()
    SF_CLIENT_ID: str = os.getenv("SF_CLIENT_ID", "").strip()
    SF_CLIENT_SECRET: str = os.getenv("SF_CLIENT_SECRET", "").strip()
    API_SECRET_KEY: str = os.getenv("API_SECRET_KEY", "").strip()
    TOKEN_TTL_SECONDS: int = 3000

    def validate(self) -> None:
        if not all([self.SF_DOMAIN, self.SF_CLIENT_ID, self.SF_CLIENT_SECRET, self.API_SECRET_KEY]):
            raise RuntimeError(
                "Variáveis obrigatórias ausentes no .env (SF_DOMAIN, SF_CLIENT_ID, "
                "SF_CLIENT_SECRET, API_SECRET_KEY)."
            )


settings = Settings()
settings.validate()