import logging
from typing import Annotated

from agent_framework import tool
from pydantic import Field

from backend.app.services.retrieval_service import (
    RetrievalService,
    CountryCode
)


logger = logging.getLogger(__name__)


def create_retrieval_tool(
    retrieval_service: RetrievalService
):

    @tool(
        name="search_hr_policy",
        description=(
            "Search approved HR policy documents "
            "for a specific employment country."
        ),
        approval_mode="never_require"
    )
    async def search_hr_policy(

        question: Annotated[
            str,
            Field(
                description="The HR policy search question",
                min_length=1,
                max_length=4000
            )
        ],

        country: Annotated[
            CountryCode,
            Field(
                description="Employment country code"
            )
        ]

    ) -> dict:

        logger.info(
            "HR policy retrieval requested | country=%s",
            country
        )

        documents = await retrieval_service.search(
            question=question,
            country=country
        )

        logger.info(
            "Retrieved %s policy chunks",
            len(documents)
        )

        return {
            "country": country,
            "document_count": len(documents),
            "documents": documents
        }

    return search_hr_policy