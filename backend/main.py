import logging
from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from google.auth.exceptions import DefaultCredentialsError

from app.core.config import get_settings
from app.db.firestore import close_firestore_client, create_firestore_client
from app.routers.router import router

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(application: FastAPI) -> AsyncGenerator[None, None]:
    settings = get_settings()
    try:
        application.state.db = create_firestore_client(settings)
    except DefaultCredentialsError as exc:
        logger.warning(
            "Firestore credentials not found (%s). Set FIRESTORE_EMULATOR_HOST, "
            "GOOGLE_APPLICATION_CREDENTIALS, or run `gcloud auth application-default login`.",
            exc,
        )
        application.state.db = None

    try:
        yield
    finally:
        await close_firestore_client(getattr(application.state, "db", None))


app = FastAPI(title="Team6 API", lifespan=lifespan)
app.include_router(router)
