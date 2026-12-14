import time
from typing import Optional
import httpx
from simple_salesforce import Salesforce
from app.config import settings


class SalesforceManager:
    def __init__(self) -> None:
        self._client: Optional[Salesforce] = None
        self._expires_at: float = 0.0

    def get_client(self, force_refresh: bool = False) -> Salesforce:
        agora = time.time()
        if not force_refresh and self._client is not None and agora < self._expires_at:
            return self._client

        resp = httpx.post(
            f"{settings.SF_DOMAIN}/services/oauth2/token",
            data={
                "grant_type": "client_credentials",
                "client_id": settings.SF_CLIENT_ID,
                "client_secret": settings.SF_CLIENT_SECRET,
            },
            timeout=15.0,
        )
        resp.raise_for_status()
        auth = resp.json()

        self._client = Salesforce(
            instance_url=auth["instance_url"],
            session_id=auth["access_token"],
        )
        self._expires_at = agora + settings.TOKEN_TTL_SECONDS
        return self._client


sf_manager = SalesforceManager()