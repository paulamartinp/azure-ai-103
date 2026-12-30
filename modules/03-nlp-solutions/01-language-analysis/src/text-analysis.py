"""
Module: Text Analysis with Azure AI Language in Foundry Tools
Description: This script processes hotel review files from a local directory,
connects to Azure AI Language using DefaultAzureCredential, and performs:
1. Language detection
2. Named Entity Recognition (NER)
3. Personally Identifiable Information (PII) detection and redaction
"""

from dotenv import load_dotenv
import os

# Import namespaces for Azure credentials and Text Analytics
from azure.identity import DefaultAzureCredential
from azure.ai.textanalytics import TextAnalyticsClient


def main():
    try:
        # Clear the console for a clean workspace
        os.system("cls" if os.name == "nt" else "clear")
        print("[DEBUG] Console cleared successfully.")

        # Get Configuration Settings from .env file
        print("[DEBUG] Loading environment variables...")
        load_dotenv()
        foundry_endpoint = os.getenv("FOUNDRY_ENDPOINT")
        print(f"[DEBUG] Retrieved Foundry Endpoint!")

        # Create client using endpoint and Azure Default Credentials
        print("[DEBUG] Initializing DefaultAzureCredential and TextAnalyticsClient...")
        credential = DefaultAzureCredential()
        ai_client = TextAnalyticsClient(
            endpoint=foundry_endpoint, credential=credential
        )
        print("[DEBUG] TextAnalyticsClient successfully created.")

        # Analyze each text file in the reviews folder
        reviews_folder = "reviews"
        if not os.path.exists(reviews_folder):
            print(f"[DEBUG] Warning: Directory '{reviews_folder}' not found.")
            return

        files = os.listdir(reviews_folder)
        print(f"[DEBUG] Found {len(files)} file(s) in the '{reviews_folder}' folder.")

        for file_name in files:
            file_path = os.path.join(reviews_folder, file_name)
            print(f"\n[DEBUG] Reading file contents for: {file_name}")
            print("-" * 30 + "\n" + file_name)

            # Read the file contents
            with open(file_path, encoding="utf8") as f:
                text = f.read()
            print(
                f"[DEBUG] File text loaded successfully (Length: {len(text)} characters)."
            )
            print("\n" + text)

            # Get language detection
            print("[DEBUG] Calling detect_language API...")
            detectedLanguage = ai_client.detect_language(documents=[text])[0]
            print("\nLanguage: {}".format(detectedLanguage.primary_language.name))
            print(
                f"[DEBUG] Language detected with confidence score: {detectedLanguage.primary_language.confidence_score}"
            )

            # Note: Each review is analyzed individually in this example.
            # Alternatively, you can pass a collection of documents in a single call.
            # The index [0] specifies the first (and only) document response.

            # Get named entities
            print("[DEBUG] Calling recognize_entities API...")
            entities = ai_client.recognize_entities(documents=[text])[0].entities
            if len(entities) > 0:
                print("\nEntities")
                for entity in entities:
                    print("\t{} ({})".format(entity.text, entity.category))
                print(f"[DEBUG] Total entities found: {len(entities)}")
            else:
                print("[DEBUG] No entities detected in this document.")

            # Get PII (Personally Identifiable Information)
            print("[DEBUG] Calling recognize_pii_entities API...")
            pii_result = ai_client.recognize_pii_entities(documents=[text])[0]
            pii_entities = pii_result.entities

            if len(pii_entities) > 0:
                print("\nPII Entities")
                for pii_entity in pii_entities:
                    print("\t{} ({})".format(pii_entity.text, pii_entity.category))
                print(f"[DEBUG] Total PII entities found: {len(pii_entities)}")
                print("Redacted Text:\n {}".format(pii_result.redacted_text))
            else:
                print("[DEBUG] No PII entities detected in this document.")

    except Exception as ex:
        print(f"\n[ERROR] An exception occurred during execution:")
        print(ex)


if __name__ == "__main__":
    print("[DEBUG] Starting application execution...")
    main()
    print("\n[DEBUG] Application execution finished.")
