from pathlib import Path

from agent_framework import Agent
from agent_framework.foundry import FoundryChatClient

from backend.app.core.config import settings


PROMPT_PATH = (
    Path(__file__).resolve().parents[1]
    / "prompts"
    / "hr_system_prompt.md"
)


def create_foundry_client(credential):

    return FoundryChatClient(
        project_endpoint=settings.FOUNDRY_PROJECT_ENDPOINT,
        model=settings.FOUNDRY_MODEL,
        credential=credential,
        timeout=60
    )


def create_hr_agent(client, tools=None):

    instructions = PROMPT_PATH.read_text(
        encoding="utf-8"
    )

    return Agent(
        name="HammerHRPolicyAgent",
        client=client,
        instructions=instructions,
        tools=tools or []
    )