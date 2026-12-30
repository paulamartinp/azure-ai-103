"""
Azure AI Foundry / OpenAI API Chat Application with Tools

This script demonstrates how to extend an LLM-based chat application by integrating
external tools using the OpenAI Python SDK and Azure AI Foundry.

LAB PROGRESSION & KEY CONCEPTS DEMONSTRATED:
-------------------------------------------
1. Vector Store Creation & File Ingestion:
   - Uses `openai_client.vector_stores.create()` to initialize a vector store ("travel-brochures").
   - Automatically finds PDF files in the local `brochures/` folder using `glob.glob()`.
   - Uses `upload_and_poll()` to upload document streams and process vector embeddings.

2. Tool Integration in Responses API (`tools` parameter):
   - `file_search`: Connects to the created vector store ID to perform Retrieval-Augmented
     Generation (RAG) over Margie's Travel PDF brochures.
   - `web_search`: Enables real-time internet searches for destination updates, events, or travel advice.

3. System Instructions & Tool Selection:
   - Passes custom `instructions` directing the model on when to query the local vector store
     vs. performing web searches based on user prompts.

4. Conversation Tracking (State Management):
   - Maintains multi-turn context alongside tool execution by passing
     `previous_response_id=last_response_id` on each request.

AUTHENTICATION:
---------------
Uses Microsoft Entra ID (Azure AD) via `DefaultAzureCredential` and
`get_bearer_token_provider` scoped to 'https://ai.azure.com/.default'.
"""

import glob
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

        # Initialize the OpenAI client targeting Azure AI Foundry project endpoint
        token_provider = get_bearer_token_provider(
            DefaultAzureCredential(), "https://ai.azure.com/.default"
        )

        openai_client = OpenAI(base_url=azure_openai_endpoint, api_key=token_provider)

        # =========================================================================
        # VECTOR STORE SETUP: Upload travel brochures for Retrieval-Augmented Gen
        # =========================================================================
        print("Creating vector store and uploading files...")
        vector_store = openai_client.vector_stores.create(name="travel-brochures")

        # Calculate the absolute path to the 'brochures' directory relative to this script file
        script_dir = os.path.dirname(os.path.abspath(__file__))
        brochures_dir = os.path.join(script_dir, "brochures", "*.pdf")

        # Collect and open PDF files
        file_streams = [open(f, "rb") for f in glob.glob(brochures_dir)]
        if not file_streams:
            print(f"No PDF files found matching path: {brochures_dir}")
            return

        # Upload files and block until vector indexing is complete
        file_batch = openai_client.vector_stores.file_batches.upload_and_poll(
            vector_store_id=vector_store.id, files=file_streams
        )

        # Clean up file handles
        for f in file_streams:
            f.close()

        print(f"Vector store created with {file_batch.file_counts.completed} files.")

        # Track conversation state across turns
        last_response_id = None

        # Loop until the user wants to quit
        while True:
            input_text = input('\nEnter a question (or type "quit" to exit): ')
            if input_text.lower() == "quit":
                break
            if len(input_text.strip()) == 0:
                print("Please enter a question.")
                continue

            # =========================================================================
            # RESPONSES API WITH TOOLS: Combine RAG (file_search) & Web Search
            # =========================================================================
            response = openai_client.responses.create(
                model=model_deployment,
                instructions="""
                You are a travel assistant that provides information on travel services available from Margie's Travel.
                Answer questions about services offered by Margie's Travel using the provided travel brochures.
                Search the web for general information about destinations or current travel advice.
                """,
                input=input_text,
                previous_response_id=last_response_id,
                tools=[
                    {
                        "type": "file_search",
                        "vector_store_ids": [vector_store.id],
                    },
                    {"type": "web_search"},
                ],
            )

            print("\n" + response.output_text)

            # Preserve response ID to maintain context in the next conversation turn
            last_response_id = response.id

    except Exception as ex:
        print(f"\nExecution error: {ex}")


if __name__ == "__main__":
    main()
