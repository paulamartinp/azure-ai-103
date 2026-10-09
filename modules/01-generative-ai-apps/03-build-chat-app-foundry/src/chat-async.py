"""
Azure AI Foundry / OpenAI Async API Chat Application

This script demonstrates how to build an asynchronous chat application using
the AsyncOpenAI client and Azure AI Foundry.

LAB PROGRESSION & KEY ASYNC CONCEPTS:
------------------------------------
1. Asynchronous Execution (`asyncio` / `AsyncOpenAI`):
   - Uses Python's `asyncio` event loop for non-blocking I/O operations.
   - Initialized with `AsyncOpenAI` and `azure.identity.aio.DefaultAzureCredential`
     for asynchronous authentication handling.

2. Non-blocking API Calls (`await`):
   - Executes calls to the Responses API asynchronously using `await async_client.responses.create()`.
   - Improves application responsiveness during long-running model operations.

3. Conversation Tracking (State Management):
   - Maintains conversational continuity across turns by passing
     `previous_response_id=last_response_id` on each request.

4. Asynchronous Resource Cleanup:
   - Proper session management using a `finally` block to execute
     `await credential.close()` and release underlying HTTP connections cleanly.

AUTHENTICATION:
---------------
Uses Microsoft Entra ID (Azure AD) via asynchronous credentials
`azure.identity.aio.DefaultAzureCredential` scoped to 'https://ai.azure.com/.default'.
"""

import asyncio
import os
from azure.identity.aio import DefaultAzureCredential, get_bearer_token_provider
from dotenv import load_dotenv
from openai import AsyncOpenAI


async def main():
    # Clear the console
    os.system("cls" if os.name == "nt" else "clear")

    credential = None
    try:
        # Get configuration settings
        load_dotenv()
        azure_openai_endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
        model_deployment = os.getenv("MODEL_DEPLOYMENT")

        # Initialize an async Azure AD credential and token provider
        credential = DefaultAzureCredential()
        token_provider = get_bearer_token_provider(
            credential, "https://ai.azure.com/.default"
        )

        # Initialize the asynchronous OpenAI client
        async_client = AsyncOpenAI(
            base_url=azure_openai_endpoint, api_key=token_provider
        )

        # Track responses to maintain conversation context
        last_response_id = None

        # Loop until the user wants to quit
        while True:
            input_text = input('\nEnter a prompt (or type "quit" to exit): ')
            if input_text.lower() == "quit":
                break
            if len(input_text.strip()) == 0:
                print("Please enter a prompt.")
                continue

            # =========================================================================
            # ASYNC RESPONSES API: Await model response with conversation tracking
            # =========================================================================
            response = await async_client.responses.create(
                model=model_deployment,
                instructions="You are a helpful AI assistant that answers questions and provides information.",
                input=input_text,
                previous_response_id=last_response_id,
            )

            assistant_text = response.output_text
            print("\nAssistant:", assistant_text)

            # Preserve response ID for the next turn in the conversation
            last_response_id = response.id

    except Exception as ex:
        print(f"\nExecution error: {ex}")

    finally:
        # Close the async client session cleanly
        if credential:
            await credential.close()


if __name__ == "__main__":
    asyncio.run(main())
