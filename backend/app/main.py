import logging
from pathlib import Path
from fastapi.staticfiles import StaticFiles

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from azure.search.documents.aio import SearchClient

from backend.app.core.config import settings
from backend.app.core.logging import configure_logging
from backend.app.core.azure_auth import (
    create_azure_credential
)

from backend.app.api.v1 import health, chat

from backend.app.agents.hr_agent import (
    create_foundry_client,
    create_hr_agent
)

from backend.app.services.retrieval_service import (
    RetrievalService
)

from backend.app.tools.retrieval import (
    create_retrieval_tool
)

from backend.app.services.chat_service import (
    ChatService
)


configure_logging()

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):

    logger.info("Starting Hammer AI")

    async with create_azure_credential() as credential:

        async with SearchClient(
            endpoint=settings.AZURE_SEARCH_ENDPOINT,
            index_name=settings.AZURE_SEARCH_INDEX,
            credential=credential
        ) as search_client:

            retrieval_service = RetrievalService(
                search_client
            )

            retrieval_tool = create_retrieval_tool(
                retrieval_service
            )

            foundry_client = create_foundry_client(
                credential
            )

            agent = create_hr_agent(
                client=foundry_client,
                tools=[retrieval_tool]
            )

            app.state.chat_service = ChatService(agent)

            logger.info("Hammer AI agent initialised")

            try:
                yield

            finally:
                logger.info("Shutting down Hammer AI")


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="Hammer AI - Global HR Policy Assistant",
    debug=settings.APP_DEBUG,
    lifespan=lifespan,
    docs_url=(
        "/docs"
        if settings.APP_ENV == "development"
        else None
    ),
    redoc_url=(
        "/redoc"
        if settings.APP_ENV == "development"
        else None
    ),
    openapi_url=(
        "/openapi.json"
        if settings.APP_ENV == "development"
        else None
    )
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type"]
)


app.include_router(
    health.router,
    prefix=settings.API_V1_PREFIX
)

app.include_router(
    chat.router,
    prefix=settings.API_V1_PREFIX
)

FRONTEND_DIR = (
    Path(__file__).resolve().parents[2]
    / "frontend"
    / "dist"
)

if FRONTEND_DIR.is_dir():

    app.mount(
        "/",
        StaticFiles(
            directory=str(FRONTEND_DIR),
            html=True
        ),
        name="frontend"
    )


