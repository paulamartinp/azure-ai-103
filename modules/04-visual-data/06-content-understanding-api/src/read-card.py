"""Azure AI Content Understanding Business Card Analysis Script.

This module provides a command-line utility to analyze business card images
using Azure AI Content Understanding, save the raw JSON results, and print
extracted field values with comprehensive debug output.
"""

from dotenv import load_dotenv
import os
import sys
import json
from azure.ai.contentunderstanding import ContentUnderstandingClient
from azure.core.credentials import AzureKeyCredential
from azure.core.exceptions import AzureError


def main():
    """Loads configuration and executes the business card analysis workflow.

    This function performs the following steps:
        1. Clears the console window.
        2. Determines the target image file (from command-line argument or default 'biz-card-1.png').
        3. Loads environment configuration variables from the .env file.
        4. Invokes the analyze_card function to process the image.

    Raises:
        AzureError: Catches and displays Azure-specific service errors.
        Exception: Catches and displays any unexpected runtime errors.
    """
    # Clear the console
    os.system("cls" if os.name == "nt" else "clear")
    print("[DEBUG] Console cleared successfully.")

    try:
        # Get the business card
        image_file = "biz-card-1.png"
        if len(sys.argv) > 1:
            image_file = sys.argv[1]
        print(f"[DEBUG] Target image file selected: {image_file}")

        # Get config settings
        load_dotenv()
        ai_svc_endpoint = os.getenv("ENDPOINT")
        ai_svc_key = os.getenv("KEY")
        analyzer = os.getenv("ANALYZER_NAME")
        print(
            f"[DEBUG] Loaded configuration. Endpoint: {ai_svc_endpoint} | Analyzer Name: {analyzer}"
        )

        # Analyze the business card
        print("[DEBUG] Initiating business card analysis process...")
        analyze_card(image_file, analyzer, ai_svc_endpoint, ai_svc_key)

        print("\n")

    except AzureError as err:
        print(f"\n[ERROR] Azure service error occurred: {err.message}")
    except Exception as ex:
        print(f"\n[ERROR] An unexpected error occurred: {ex}")


def analyze_card(image_file, analyzer, endpoint, key):
    """Analyzes a business card image using Azure AI Content Understanding.

    Args:
        image_file (str): Path to the image file to be analyzed.
        analyzer (str): The unique identifier/name for the analyzer.
        endpoint (str): The Azure AI Content Understanding service endpoint.
        key (str): The subscription API key for authentication.
    """
    # Use Content Understanding to analyze the image
    print(f"Analyzing {image_file}")
    print("[DEBUG] Initializing AzureKeyCredential and Content Understanding client...")

    # Create the Content Understanding client
    client = ContentUnderstandingClient(
        endpoint=endpoint, credential=AzureKeyCredential(key)
    )
    print("[DEBUG] Content Understanding client initialized successfully.")

    # Read the image data
    if not os.path.exists(image_file):
        raise FileNotFoundError(f"Image file not found: {image_file}")

    print(f"[DEBUG] Reading binary data from {image_file}...")
    with open(image_file, "rb") as file:
        image_data = file.read()
    print(f"[DEBUG] Successfully read {len(image_data)} bytes.")

    # Submit the image for analysis
    print("Submitting request...")
    print("[DEBUG] Submitting analysis request via begin_analyze_binary...")
    poller = client.begin_analyze_binary(analyzer_id=analyzer, binary_input=image_data)
    print("[DEBUG] Poller created successfully. Waiting for completion...")

    # Wait for the analysis to complete
    result = poller.result()
    print("[DEBUG] Analysis result retrieved successfully.")
    print("Analysis succeeded:\n")

    # Save JSON results to a file
    output_file = "results.json"
    print(f"[DEBUG] Saving raw JSON results to '{output_file}'...")
    with open(output_file, "w") as json_file:
        json.dump(dict(result), json_file, indent=4, default=str)
        print(f"Response saved in {output_file}\n")

    # Iterate through the contents and extract fields
    print("[DEBUG] Iterating through result contents and extracting fields...")
    if result.contents:
        for content in result.contents:
            if hasattr(content, "fields") and content.fields:
                for field_name, field_data in content.fields.items():
                    value = field_data.value if hasattr(field_data, "value") else None
                    print(f"{field_name}: {value}")
    else:
        print("[DEBUG] No content items found in analysis result.")


if __name__ == "__main__":
    main()
