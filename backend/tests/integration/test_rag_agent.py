import asyncio

from azure.search.documents.aio import SearchClient

from backend.app.core.config import settings
from backend.app.core.azure_auth import (
    create_azure_credential
)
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


async def test_rag_agent():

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

            response = await agent.run(
                "What is my annual leave entitlement in denmark"
                "answer in english"
            )

            print("\nHammer AI Response:\n")
            print(response.text)


if __name__ == "__main__":
    asyncio.run(test_rag_agent())