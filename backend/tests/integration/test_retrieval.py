import asyncio

from azure.search.documents.aio import SearchClient

from backend.app.core.config import settings
from backend.app.core.azure_auth import create_azure_credential


async def test_retrieval():

    async with create_azure_credential() as credential:

        async with SearchClient(
            endpoint=settings.AZURE_SEARCH_ENDPOINT,
            index_name=settings.AZURE_SEARCH_INDEX,
            credential=credential
        ) as client:

            print("Total chunks:", await client.get_document_count())

            # Test 1: Retrieve without filters
            results = await client.search(
                search_text="*",
                select=["title", "country", "language"],
                include_total_count=True,
                top=5
            )

            print("\nUnfiltered count:", await results.get_count())

            async for doc in results:
                print(doc)

            # Test 2: Retrieve Denmark documents
            results = await client.search(
                search_text="*",
                filter="country eq 'DK'",
                select=["title", "country", "language"],
                include_total_count=True,
                top=5
            )

            print("\nDenmark count:", await results.get_count())

            async for doc in results:
                print(doc)


if __name__ == "__main__":
    asyncio.run(test_retrieval())