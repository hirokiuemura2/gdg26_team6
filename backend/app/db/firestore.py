import inspect
import os
from pathlib import Path

from fastapi import HTTPException, Request, status
from google.cloud.firestore import AsyncClient
from google.oauth2 import service_account

from app.core.config import Settings


def create_firestore_client(settings: Settings) -> AsyncClient:
    """Create a Firestore AsyncClient using the emulator, key file, or ADC."""
    emulator_host = settings.firestore_emulator_host or os.environ.get("FIRESTORE_EMULATOR_HOST")
    if emulator_host:
        os.environ["FIRESTORE_EMULATOR_HOST"] = emulator_host
        return AsyncClient(
            project=settings.gcp_project_id or "demo-project",
            database=settings.firestore_database_id,
        )

    if settings.google_application_credentials:
        credentials_path = Path(settings.google_application_credentials)
        if not credentials_path.is_file():
            raise FileNotFoundError(
                f"GOOGLE_APPLICATION_CREDENTIALS file not found: {credentials_path}"
            )
        credentials = service_account.Credentials.from_service_account_file(
            str(credentials_path)
        )
        return AsyncClient(
            project=settings.gcp_project_id or credentials.project_id,
            database=settings.firestore_database_id,
            credentials=credentials,
        )

    return AsyncClient(
        project=settings.gcp_project_id,
        database=settings.firestore_database_id,
    )


async def close_firestore_client(client: AsyncClient | None) -> None:
    """Close the Firestore AsyncClient transport channels if present."""
    if client is None:
        return
    result = client.close()
    if inspect.isawaitable(result):
        await result


def get_db(request: Request) -> AsyncClient:
    """FastAPI dependency that returns the active Firestore AsyncClient."""
    client: AsyncClient | None = getattr(request.app.state, "db", None)
    if client is None:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=(
                "Firestore client is not initialized. Set FIRESTORE_EMULATOR_HOST, "
                "GOOGLE_APPLICATION_CREDENTIALS, or configure ADC."
            ),
        )
    return client
