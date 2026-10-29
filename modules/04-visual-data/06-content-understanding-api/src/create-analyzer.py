"""Azure AI Content Understanding Analyzer Creation Script.

This module loads a custom schema from a JSON file and creates or replaces
an analyzer in Azure AI Content Understanding using an API key credential.
"""

from dotenv import load_dotenv
import os
import json
from azure.ai.contentunderstanding import ContentUnderstandingClient
from azure.core.credentials import AzureKeyCredential
from azure.core.exceptions import AzureError


def main():
    """Loads schema configuration and environment settings to create an analyzer.

    This function performs the following steps:
        1. Clears the console window.
        2. Loads the business card schema from 'biz-card.json'.
        3. Loads configuration settings from the .env file (ENDPOINT, KEY, ANALYZER_NAME).
        4. Calls create_analyzer to deploy/replace the analyzer in Azure.

    Raises:
        AzureError: Catches and displays Azure-specific service errors.
        Exception: Catches and displays any unexpected runtime errors.
    """
    # Clear the console
    os.system("cls" if os.name == "nt" else "clear")
    print("[DEBUG] Console cleared successfully.")

    try:
        # Get the business card schema
        print("[DEBUG] Opening and loading 'biz-card.json' schema file...")
        with open("biz-card.json", "r") as file:
            schema_json = json.load(file)

        card_schema = json.dumps(schema_json)
        print("[DEBUG] Schema successfully loaded and serialized.")

        # Get config settings
        load_dotenv()
        ai_svc_endpoint = os.getenv("ENDPOINT")
        ai_svc_key = os.getenv("KEY")
        analyzer = os.getenv("ANALYZER_NAME")
        print(
            f"[DEBUG] Loaded configuration. Endpoint: {ai_svc_endpoint} | Analyzer Name: {analyzer}"
        )

        # Create the analyzer
        create_analyzer(card_schema, analyzer, ai_svc_endpoint, ai_svc_key)

        print("\n")

    except AzureError as err:
        print(f"\n[ERROR] Azure service error occurred: {err.message}")
    except Exception as ex:
        print(f"\n[ERROR] An unexpected error occurred: {ex}")


def create_analyzer(schema, analyzer, endpoint, key):
    """Creates or replaces a Content Understanding analyzer using the provided schema.

    Args:
        schema (str): JSON string containing the analyzer schema definition.
        analyzer (str): The unique identifier/name for the analyzer.
        endpoint (str): The Azure AI Content Understanding service endpoint.
        key (str): The subscription API key for authentication.
    """
    # Create a Content Understanding analyzer
    print(f"Creating {analyzer}")
    print("[DEBUG] Initializing AzureKeyCredential and Content Understanding client...")

    # Create the Content Understanding client
    client = ContentUnderstandingClient(
        endpoint=endpoint, credential=AzureKeyCredential(key)
    )
    print("[DEBUG] Content Understanding client initialized successfully.")

    # Parse the schema JSON into a ContentAnalyzer object
    print("[DEBUG] Parsing schema JSON into analyzer definition...")
    analyzer_definition = json.loads(schema)

    # Create the analyzer using the SDK (long-running operation)
    print(
        "[DEBUG] Submitting create/replace analyzer request (long-running operation)..."
    )
    poller = client.begin_create_analyzer(
        analyzer_id=analyzer, resource=analyzer_definition, allow_replace=True
    )
    print("[DEBUG] Poller created successfully. Waiting for completion...")

    # Wait for the operation to complete
    result = poller.result()
    print("[DEBUG] Analyzer creation operation completed.")
    print(f"Analyzer '{analyzer}' created successfully.")
    print(f"Status: {result['status'] if isinstance(result, dict) else 'Succeeded'}")


if __name__ == "__main__":
    main()
