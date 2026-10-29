"""Azure AI Document Intelligence Invoice Analysis Script.

This module provides a command-line utility to analyze an invoice document from a URL
using Azure AI Document Intelligence prebuilt models, parsing vendor, customer,
and total amount fields with comprehensive debug output.
"""

from dotenv import load_dotenv
import os

# Add references
from azure.core.credentials import AzureKeyCredential
from azure.core.exceptions import AzureError
from azure.ai.documentintelligence import DocumentIntelligenceClient
from azure.ai.documentintelligence.models import AnalyzeDocumentRequest


def main():
    """Loads configuration and executes the invoice analysis workflow via Document Intelligence.

    This function performs the following steps:
        1. Clears the console window.
        2. Loads environment configuration variables from the .env file (ENDPOINT, KEY).
        3. Initializes the DocumentIntelligenceClient using an API key credential.
        4. Submits a remote invoice URL for analysis using the prebuilt-invoice model.
        5. Iterates through the results and extracts Vendor Name, Customer Name, and Invoice Total.

    Raises:
        AzureError: Catches and displays Azure-specific service errors.
        Exception: Catches and displays any unexpected runtime errors.
    """
    # Clear the console
    os.system("cls" if os.name == "nt" else "clear")
    print("[DEBUG] Console cleared successfully.")

    try:
        # Get config settings
        load_dotenv()
        endpoint = os.getenv("ENDPOINT")
        key = os.getenv("KEY")
        print(f"[DEBUG] Loaded configuration. Endpoint: {endpoint}")

        # Set analysis settings
        fileUri = "https://raw.githubusercontent.com/MicrosoftLearning/mslearn-ai-information-extraction/main/Labfiles/03-document-intelligence/prebuilt/sample-invoice/sample-invoice.pdf"
        fileLocale = "en-US"
        fileModelId = "prebuilt-invoice"
        print(
            f"[DEBUG] Analysis settings configured. Model ID: {fileModelId} | Locale: {fileLocale}"
        )

        print(f"\nConnecting to Document Intelligence at: {endpoint}")
        print(f"Analyzing invoice at: {fileUri}")

        # Create the client
        print(
            "[DEBUG] Initializing AzureKeyCredential and DocumentIntelligenceClient..."
        )
        document_analysis_client = DocumentIntelligenceClient(
            endpoint=endpoint, credential=AzureKeyCredential(key)
        )
        print("[DEBUG] Document Intelligence client initialized successfully.")

        # Analyse the invoice
        print("[DEBUG] Submitting analysis request via begin_analyze_document...")
        poller = document_analysis_client.begin_analyze_document(
            fileModelId,
            AnalyzeDocumentRequest(url_source=fileUri),
            locale=fileLocale,
        )
        print("[DEBUG] Poller created successfully. Waiting for completion...")

        # Display invoice information to the user
        result = poller.result()
        print("[DEBUG] Analysis result retrieved successfully.")

        if result.documents:
            print(f"[DEBUG] Found {len(result.documents)} analyzed document(s).")
            for document in result.documents:
                vendor_name = document.fields.get("VendorName")
                if vendor_name:
                    print(
                        f"\nVendor Name: {vendor_name.get('valueString')}, with confidence {vendor_name.get('confidence')}."
                    )

                customer_name = document.fields.get("CustomerName")
                if customer_name:
                    print(
                        f"Customer Name: {customer_name.get('valueString')}, with confidence {customer_name.get('confidence')}."
                    )

                invoice_total = document.fields.get("InvoiceTotal")
                if invoice_total:
                    amount = invoice_total.get("valueCurrency", {})
                    print(
                        f"Invoice Total: {amount.get('currencySymbol', '$')}{amount.get('amount')}, with confidence {invoice_total.get('confidence')}."
                    )
        else:
            print("[DEBUG] No documents found in analysis result.")

    except AzureError as err:
        print(f"\n[ERROR] Azure service error occurred: {err.message}")
    except Exception as ex:
        print(f"\n[ERROR] An unexpected error occurred: {ex}")

    print("\nAnalysis complete.\n")


if __name__ == "__main__":
    main()
