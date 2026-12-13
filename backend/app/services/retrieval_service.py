from typing import Literal

from azure.search.documents.aio import SearchClient
from azure.search.documents.models import VectorizableTextQuery

from backend.app.core.config import settings


CountryCode = Literal["GB", "CA", "DK", "SE", "PL"]

ALLOWED_COUNTRIES = {"GB", "CA", "DK", "SE", "PL"}


class RetrievalService:

    def __init__(self, search_client: SearchClient):
        self.search_client = search_client

    async def search(
        self,
        question: str,
        country: CountryCode
    ) -> list[dict]:

        country = country.strip().upper()
        question = question.strip()

        if country not in ALLOWED_COUNTRIES:
            raise ValueError("Unsupported country code")

        if not question or len(question) > 4000:
            raise ValueError("Invalid question length")

        vector_query = VectorizableTextQuery(
            text=question,
            k_nearest_neighbors=settings.RETRIEVAL_VECTOR_K,
            fields="text_vector"
        )

        results = await self.search_client.search(
            search_text=question,
            vector_queries=[vector_query],
            filter=f"country eq '{country}'",
            vector_filter_mode="preFilter",
            query_type="semantic",
            semantic_configuration_name=(
                settings.AZURE_SEARCH_SEMANTIC_CONFIG
            ),
            select=[
                "chunk_id",
                "parent_id",
                "title",
                "chunk",
                "country",
                "language"
            ],
            top=settings.RETRIEVAL_TOP_K
        )

        documents = []

        async for result in results:

            documents.append({
                "chunk_id": result["chunk_id"],
                "parent_id": result["parent_id"],
                "title": result["title"],
                "content": result["chunk"],
                "country": result["country"],
                "language": result["language"],
                "search_score": result.get("@search.score"),
                "reranker_score": result.get(
                    "@search.reranker_score"
                )
            })

        return documents