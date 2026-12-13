import json

from backend.app.schemas.chat import (
    ChatRequest,
    ChatResponse
)


class ChatService:

    def __init__(self, agent):
        self.agent = agent

    async def chat(
        self,
        request: ChatRequest
    ) -> ChatResponse:

        prompt = json.dumps(
            {
                "employment_country": request.country,
                "response_language": request.response_language,
                "question": request.question
            },
            ensure_ascii=False
        )

        response = await self.agent.run(prompt)

        return ChatResponse(
            answer=response.text,
            country=request.country,
            status="success"
        )