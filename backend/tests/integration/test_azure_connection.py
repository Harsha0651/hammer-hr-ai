import asyncio
import sys
from contextlib import AsyncExitStack
from pathlib import Path

from azure.core.credentials import AzureKeyCredential
from azure.search.documents.aio import SearchClient

if __name__ == "__main__" and not __package__:
    # Direct file execution puts only the integration directory on sys.path.
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))

from backend.app.core.azure_auth import create_azure_credential
from backend.app.core.config import settings


async def test_connection():

    async with AsyncExitStack() as stack:
        key = settings.AZURE_SEARCH_QUERY_KEY
        credential = (
            AzureKeyCredential(key.get_secret_value())
            if key
            else await stack.enter_async_context(create_azure_credential())
        )

        async with SearchClient(
            endpoint=settings.AZURE_SEARCH_ENDPOINT,
            index_name=settings.AZURE_SEARCH_INDEX,
            credential=credential
        ) as client:

            count = await client.get_document_count()

            print("Azure AI Search connected successfully")
            print(f"Index: {settings.AZURE_SEARCH_INDEX}")
            print(f"Total chunks: {count}")


if __name__ == "__main__":
    asyncio.run(test_connection())
