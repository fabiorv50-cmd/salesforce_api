import os
import httpx
from dotenv import load_dotenv
from simple_salesforce import Salesforce

load_dotenv()

SF_DOMAIN = os.getenv("SF_DOMAIN", "").strip()
SF_CLIENT_ID = os.getenv("SF_CLIENT_ID", "").strip()
SF_CLIENT_SECRET = os.getenv("SF_CLIENT_SECRET", "").strip()


def get_salesforce_client() -> Salesforce:
    if not all([SF_DOMAIN, SF_CLIENT_ID, SF_CLIENT_SECRET]):
        raise ValueError("Credenciais da Salesforce ausentes no arquivo .env")

    resp = httpx.post(
        f"{SF_DOMAIN}/services/oauth2/token",
        data={
            "grant_type": "client_credentials",
            "client_id": SF_CLIENT_ID,
            "client_secret": SF_CLIENT_SECRET,
        },
        timeout=15.0,
    )
    resp.raise_for_status()
    auth = resp.json()

    return Salesforce(
        instance_url=auth["instance_url"],
        session_id=auth["access_token"],
    )