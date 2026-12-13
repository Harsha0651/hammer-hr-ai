import logging

from fastapi import APIRouter, HTTPException, Request

from backend.app.schemas.chat import (
    ChatRequest,
    ChatResponse
)


logger = logging.getLogger(__name__)

router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)


@router.post("", response_model=ChatResponse)
async def chat(
    payload: ChatRequest,
    request: Request
):

    try:

        chat_service = request.app.state.chat_service

        return await chat_service.chat(payload)

    except Exception:

        logger.exception("Chat execution failed")

        raise HTTPException(
            status_code=500,
            detail="Unable to process the chat request."
        )