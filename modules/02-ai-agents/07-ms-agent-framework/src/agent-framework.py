"""
Azure AI Foundry / Agent Framework & Tools Integration
------------------------------------------------------

This script demonstrates how to build an asynchronous agentic workflow using the
Microsoft Agent Framework (`agent_framework`) integrated with Azure AI Foundry chat
clients and custom tool definitions (`@tool`).

LAB PROGRESSION & KEY CONCEPTS DEMONSTRATED:
-------------------------------------------
1. Asynchronous Execution & Client Initialization:
   - Uses `asyncio` for non-blocking agent invocation and tool execution.
   - Connects to Azure AI Foundry via `FoundryChatClient` and `AzureCliCredential`.

2. Native Tool Decorators (`@tool`):
   - Leverages Pydantic fields and `Annotated` types to define schema-validated tools.
   - Controls execution behavior using approval policies (`approval_mode="never_require"`).

3. Local Context Injection & File Processing:
   - Reads local workspace data files (`data.txt`) dynamically to build contextual prompts.
   - Combines user instructions with structured file contents before sending them to the agent thread.
"""

import asyncio
import os
from pathlib import Path
from typing import Annotated

from agent_framework import Agent, tool
from agent_framework.foundry import FoundryChatClient
from azure.identity import AzureCliCredential
from dotenv import load_dotenv
from pydantic import Field

# Load local environment configuration from .env
load_dotenv()


async def main():
    """Main entry point for loading local expense data and triggering the asynchronous agent."""
    # Clear the console for a clean terminal output view
    os.system("cls" if os.name == "nt" else "clear")

    # Load the local expenses data file dynamically relative to this script
    script_dir = Path(__file__).parent
    file_path = script_dir / "data.txt"

    print(f"Loading local data file from: {file_path}")
    try:
        with file_path.open("r", encoding="utf-8") as file:
            data = file.read() + "\n"
    except FileNotFoundError:
        print(f"Error: Could not find '{file_path}'. Please ensure data.txt exists.")
        return

    # Capture interactive prompt input from the user combined with the loaded file contents
    user_prompt = input(
        f"Here is the expenses data in your file:\n\n{data}\n\nWhat would you like me to do with it?\n\n"
    )

    # Run the asynchronous agent execution pipeline
    await process_expenses_data(user_prompt, data)


async def process_expenses_data(prompt: str, expenses_data: str):
    """Initializes the Foundry chat client, configures the ExpenseClaimAgent, and processes user prompts.

    Args:
        prompt (str): The specific task requested by the user.
        expenses_data (str): The raw string contents loaded from data.txt.
    """
    print("\nInitializing Azure AI Foundry Chat Client...")

    # Establish connection using environment parameters and CLI credentials
    client = FoundryChatClient(
        project_endpoint=os.getenv("PROJECT_ENDPOINT"),
        model=os.getenv("MODEL_DEPLOYMENT_NAME"),
        credential=AzureCliCredential(),
    )

    # Initialize the Agent contextualized with specialized instructions and custom tools
    async with (
        Agent(
            client=client,
            name="ExpenseClaimAgent",
            instructions="""You are an AI assistant for expense claim submission.
                            At the user's request, create an expense claim and use the plug-in function to send an email to expenses@contoso.com with the subject 'Expense Claim' and a body that contains itemized expenses with a total.
                            Then confirm to the user that you've done so. Don't ask for any more information from the user, just use the data provided to create the email.""",
            tools=[submit_claim],
        ) as agent,
    ):
        try:
            print("\n[Agent is processing expense records and evaluating tools...]")

            # Combine the user prompt with the raw expense payload into an input message queue
            prompt_messages = [f"{prompt}: {expenses_data}"]

            # Asynchronously invoke the agent runner thread
            response = await agent.run(prompt_messages)

            # Output the agent's final synthesized response and confirmation message
            print(f"\n# Agent Response:\n{response}\n")

        except Exception as e:
            # Catch and debug runtime execution failures
            print(f"\n[Error during agent execution]: {e}")


@tool(approval_mode="never_require")
def submit_claim(
    to: Annotated[str, Field(description="Who to send the email to")],
    subject: Annotated[str, Field(description="The subject of the email.")],
    body: Annotated[str, Field(description="The text body of the email.")],
):
    """Simulates sending an email by printing formatted payload details to the console.

    Note: In a production application, this function would integrate with an SMTP service,
    Graph API, or external messaging webhook.
    """
    print("\n--- [DEBUG: TOOL EXECUTION: submit_claim] ---")
    print("To:", to)
    print("Subject:", subject)
    print("Body:\n" + body)
    print("----------------------------------------------\n")


if __name__ == "__main__":
    asyncio.run(main())
