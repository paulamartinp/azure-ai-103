"""Azure AI Text Translation Interactive Client Application.

This module provides an interactive command-line interface to translate text using
the Azure AI Translation client and Azure Entra ID authentication (DefaultAzureCredential).
"""

from dotenv import load_dotenv
import os

# import namespaces
from azure.identity import DefaultAzureCredential
from azure.ai.translation.text import *
from azure.ai.translation.text.models import InputTextItem


def main():
    """Runs an interactive text translation client loop.

    This function performs the following steps:
        1. Clears the console window.
        2. Loads configuration settings from the .env file.
        3. Initializes the Text Translation Client with Entra ID credentials.
        4. Retrieves and validates the target language from the user.
        5. Runs an interactive loop to translate user input text into the target language.

    Raises:
        Exception: Catches and displays any runtime errors encountered during configuration, authentication, or translation.
    """
    try:
        # Clear the console
        os.system("cls" if os.name == "nt" else "clear")
        print("[DEBUG] Console cleared successfully.")

        # Get Configuration Settings
        load_dotenv()
        foundry_endpoint = os.getenv("FOUNDRY_ENDPOINT")
        print(f"[DEBUG] Loaded configuration. Endpoint: {foundry_endpoint}")

        # Create client using endpoint and credential
        print("[DEBUG] Initializing DefaultAzureCredential...")
        credential = DefaultAzureCredential()
        print("[DEBUG] DefaultAzureCredential initialized successfully.")

        print("[DEBUG] Initializing TextTranslationClient...")
        client = TextTranslationClient(credential=credential, endpoint=foundry_endpoint)
        print("[DEBUG] TextTranslationClient initialized successfully.")

        # Choose target language
        print("[DEBUG] Fetching supported languages from translation service...")
        languagesResponse = client.get_supported_languages(scope="translation")
        print(
            f"[DEBUG] Total supported languages retrieved: {len(languagesResponse.translation)}"
        )

        print("{} languages supported.".format(len(languagesResponse.translation)))
        print(
            "(See https://learn.microsoft.com/azure/ai-services/translator/language-support#translation)"
        )
        print("Enter a target language code for translation (for example, 'en'):")

        targetLanguage = "xx"
        supportedLanguage = False

        print("[DEBUG] Waiting for valid target language input...")
        while supportedLanguage == False:
            targetLanguage = input()
            if targetLanguage in languagesResponse.translation.keys():
                supportedLanguage = True
                print(
                    f"[DEBUG] Target language selected and validated: {targetLanguage}"
                )
            else:
                print(f"[DEBUG] Invalid target language entered: {targetLanguage}")
                print("{} is not a supported language.".format(targetLanguage))

        # Translate text
        inputText = ""
        print("[DEBUG] Entering translation prompt loop...")
        while inputText.lower() != "quit":
            inputText = input("Enter text to translate ('quit' to exit): ")
            print(f"[DEBUG] Received user input length: {len(inputText)}")

            if inputText.lower() == "quit":
                print("[DEBUG] Exit condition met. Breaking out of translation loop.")
                break

            if len(inputText) > 0:
                print(
                    "[DEBUG] Preparing input text elements for translation request..."
                )
                input_text_elements = [InputTextItem(text=inputText)]

                print(
                    f"[DEBUG] Sending translation request to target language: {targetLanguage}..."
                )
                translationResponse = client.translate(
                    body=input_text_elements, to_language=[targetLanguage]
                )
                print("[DEBUG] Translation response received successfully.")

                translation = translationResponse[0] if translationResponse else None
                if translation:
                    sourceLanguage = translation.detected_language
                    for translated_text in translation.translations:
                        print(f"[DEBUG] Formatting translation result for output.")
                        print(
                            f"'{inputText}' was translated from {sourceLanguage.language} to {translated_text.to} as '{translated_text.text}'."
                        )

    except Exception as ex:
        print(f"\n[ERROR] An error occurred during execution: {ex}")


if __name__ == "__main__":
    main()
