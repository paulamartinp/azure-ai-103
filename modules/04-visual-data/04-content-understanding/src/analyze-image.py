"""Azure AI Content Understanding Interactive Client Application.

This module provides an interactive command-line interface to analyze images
using Azure AI Content Understanding and Azure Entra ID authentication
(DefaultAzureCredential).
"""

import sys
import os
from dotenv import load_dotenv

# Add references
from azure.ai.contentunderstanding import ContentUnderstandingClient
from azure.ai.contentunderstanding.models import AnalysisInput, AnalysisResult
from azure.core.exceptions import AzureError
from azure.identity import DefaultAzureCredential


def main():
    """Runs an interactive loop for analyzing images with Azure AI Content Understanding.

    This function performs the following steps:
        1. Clears the console window.
        2. Loads configuration settings from the .env file.
        3. Initializes the Azure Content Understanding client using DefaultAzureCredential.
        4. Prompts the user to select a file (1, 2, or 3) and sends it for analysis.
        5. Parses and prints structured description and tag fields from the analysis results.

    Raises:
        AzureError: Catches and displays Azure-specific service errors.
        Exception: Catches and displays any unexpected runtime errors.
    """
    # Clear the console
    os.system("cls" if os.name == "nt" else "clear")
    print("[DEBUG] Console cleared successfully.")

    # Get configuration settings
    load_dotenv()
    endpoint = os.getenv("ENDPOINT")
    analyzer_id = os.getenv("ANALYZER")
    api_version = "2025-11-01"
    print(
        f"[DEBUG] Loaded configuration. Endpoint: {endpoint} | Analyzer ID: {analyzer_id}"
    )

    # Set up Content Understanding client
    print(
        "[DEBUG] Initializing DefaultAzureCredential and Content Understanding client..."
    )
    credential = DefaultAzureCredential()
    try:
        client = ContentUnderstandingClient(
            endpoint=endpoint, credential=credential, api_version=api_version
        )
        print("[DEBUG] Content Understanding client initialized successfully.")
    except Exception as ex:
        print(f"\n[ERROR] Failed to initialize client: {ex}")
        sys.exit(1)

    # Loop for interactive file selection
    print("[DEBUG] Entering interactive file analysis loop...")
    while True:
        file_no = input(
            "\nChoose a file (1, 2, or 3), or anything else to exit: "
        ).strip()
        print(f"[DEBUG] User selection received: '{file_no}'")

        if file_no not in ["1", "2", "3"]:
            print("[DEBUG] Exit condition met. Breaking out of analysis loop.")
            break

        file_path = f"images/image{file_no}.jpg"
        print(f"[DEBUG] Resolved file path: {file_path}")

        if not os.path.exists(file_path):
            print(f"\n[ERROR] File not found: {file_path}")
            continue

        try:
            print(f"[DEBUG] Reading binary data from {file_path}...")
            with open(file_path, "rb") as f:
                file_bytes = f.read()
            print(f"[DEBUG] Successfully read {len(file_bytes)} bytes.")

            print(f"Analyzing with {analyzer_id} analyzer...")
            print(f"  File: {file_path}\n")

            # Analyze the file
            print(
                "[DEBUG] Submitting analysis request to Content Understanding service..."
            )
            poller = client.begin_analyze(
                analyzer_id=analyzer_id,
                inputs=[AnalysisInput(data=file_bytes)],
            )
            print("[DEBUG] Poller created successfully. Waiting for completion...")
            result: AnalysisResult = poller.result()
            print("[DEBUG] Analysis result retrieved successfully.")

        except AzureError as err:
            print(f"\n[ERROR] Azure service error occurred: {err.message}")
            continue
        except Exception as ex:
            print(f"\n[ERROR] An unexpected error occurred: {ex}")
            continue

        # Parse results
        print("[DEBUG] Parsing result contents and extracted fields...")
        if result.contents and len(result.contents) > 0:
            for field in result.contents[0].fields:
                if field == "Description":
                    print(
                        f"{field}:\n{result.contents[0].fields[field].value_string}\n"
                    )
                elif field == "Tags":
                    print(f"{field}:")
                    for tag in result.contents[0].fields[field].value_array:
                        print("  -", tag.value_string)
        else:
            print("[DEBUG] No content fields returned in the analysis result.")


if __name__ == "__main__":
    main()
