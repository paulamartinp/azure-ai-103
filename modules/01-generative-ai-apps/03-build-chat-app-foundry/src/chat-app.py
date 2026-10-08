"""
Azure AI Foundry / OpenAI API Chat Application

This script demonstrates the evolution and key differences when interacting with LLMs
in Azure AI Foundry using the OpenAI Python SDK.

LAB PROGRESSION & CONCEPTS TESTED:
----------------------------------
1. ChatCompletions API (Legacy / Standard method):
   - Uses `openai_client.chat.completions.create()`.
   - Passes conversation history as a JSON collection
     ([{"role": "system", ...}, {"role": "user", ...}]).

2. Responses API (Modern / Streamlined method):
   - Uses `openai_client.responses.create()`.
   - Simplifies syntax by separating system prompts into `instructions`
     and user prompts into `input`.

3. Conversation Tracking (State Management):
   - By default, the Responses API is stateless (it does not retain context).
   - Solution: Pass `previous_response_id=last_response_id` on each turn
     to thread consecutive messages together.

4. Streaming Responses (Real-time UI/CLI feedback):
   - Uses `stream=True` with the Responses API.
   - Listens for `response.output_text.delta` events to print partial chunks
     incrementally, significantly reducing perceived latency.

AUTHENTICATION:
---------------
Uses Microsoft Entra ID (Azure AD) via `DefaultAzureCredential` and
`get_bearer_token_provider` scoped to 'https://ai.azure.com/.default'.
"""

import os
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from dotenv import load_dotenv
from openai import OpenAI


def main():
    # Clear the console
    os.system("cls" if os.name == "nt" else "clear")

    try:
        # Get configuration settings
        load_dotenv()
        azure_openai_endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
        model_deployment = os.getenv("MODEL_DEPLOYMENT")

        # Initialize Azure AD token provider
        token_provider = get_bearer_token_provider(
            DefaultAzureCredential(), "https://ai.azure.com/.default"
        )

        # Initialize the OpenAI client targeting Azure AI Foundry project endpoint
        openai_client = OpenAI(base_url=azure_openai_endpoint, api_key=token_provider)

        # Track responses to maintain conversation state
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
            # STEP 1: ChatCompletions API (Kept for historical reference)
            # =========================================================================
            # completion = openai_client.chat.completions.create(
            #     model=model_deployment,
            #     messages=[
            #         {
            #             "role": "system",
            #             "content": "You are a helpful AI assistant that answers questions and provides information.",
            #         },
            #         {"role": "user", "content": input_text},
            #     ],
            # )
            # print(completion.choices[0].message.content)

            # =========================================================================
            # STEP 2 & 3: Responses API without Streaming (Synchronous / Blocking)
            # =========================================================================
            # response = openai_client.responses.create(
            #     model=model_deployment,
            #     instructions="You are a helpful AI assistant that answers questions and provides information.",
            #     input=input_text,
            #     previous_response_id=last_response_id,
            # )
            # print(response.output_text)
            # last_response_id = response.id

            # =========================================================================
            # STEP 4: Responses API with Streaming & Conversation Tracking (ACTIVE)
            # =========================================================================
            stream = openai_client.responses.create(
                model=model_deployment,
                instructions="You are a helpful AI assistant that answers questions and provides information.",
                input=input_text,
                previous_response_id=last_response_id,
                stream=True,
            )

            # Process chunks in real-time as they arrive from the model
            for event in stream:
                if event.type == "response.output_text.delta":
                    print(event.delta, end="", flush=True)
                elif event.type == "response.completed":
                    # Store response ID to preserve context for the next turn
                    last_response_id = event.response.id

            print()  # Add newline after response stream finishes

    except Exception as ex:
        print(f"\nExecution error: {ex}")


if __name__ == "__main__":
    main()
