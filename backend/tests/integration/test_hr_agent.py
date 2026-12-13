import asyncio

from backend.app.core.azure_auth import (
    create_azure_credential
)

from backend.app.agents.hr_agent import (
    create_foundry_client,
    create_hr_agent
)


async def test_agent():

    async with create_azure_credential() as credential:

        client = create_foundry_client(credential)

        agent = create_hr_agent(client)

        response = await agent.run(
            "Introduce yourself in two sentences."
        )

        print("\nMAF Agent connected successfully")
        print(f"\nAgent response:\n{response.text}")


if __name__ == "__main__":
    asyncio.run(test_agent())