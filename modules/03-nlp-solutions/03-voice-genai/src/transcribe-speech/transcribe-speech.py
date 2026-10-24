import os
from pathlib import Path
from playsound3 import playsound
from dotenv import load_dotenv

# import namespaces
from openai import AzureOpenAI
from azure.identity import DefaultAzureCredential, get_bearer_token_provider


def main():
    """Plays a local audio file and transcribes its contents using the Azure OpenAI audio transcription service.

    This function performs the following steps:
        1. Clears the console window.
        2. Loads environment variables (.env) for the model endpoint and deployment name.
        3. Locates and plays the local 'speech.wav' audio file.
        4. Authenticates via Azure AD (DefaultAzureCredential) and initializes the AzureOpenAI client.
        5. Opens the audio file in binary read mode and sends it to the transcription model deployment.
        6. Prints the resulting transcription text to the console.

    Raises:
        Exception: Captures and displays any error occurring during configuration, audio playback, client authentication, or transcription.
    """
    try:
        # Clear the console
        os.system("cls" if os.name == "nt" else "clear")
        print("[DEBUG] Console cleared successfully.")

        # Get Configuration Settings
        load_dotenv()
        endpoint = os.getenv("MODEL_ENDPOINT")
        model_deployment = os.getenv("MODEL_NAME")
        file_path = Path(__file__).parent / "speech.wav"

        print(f"[DEBUG] Target audio file path: {file_path}")

        # Play the speech file
        print("[DEBUG] Playing audio file locally...")
        playsound(file_path)
        print("[DEBUG] Audio playback completed.")

        # Create the Azure OpenAI client
        print("[DEBUG] Setting up Azure AD token provider and client credentials...")
        token_provider = get_bearer_token_provider(
            DefaultAzureCredential(), "https://ai.azure.com/.default"
        )

        client = AzureOpenAI(
            azure_endpoint=endpoint,
            azure_ad_token_provider=token_provider,
            api_version="2025-03-01-preview",
        )
        print("[DEBUG] Azure OpenAI client initialized successfully.")

        # Call model to transcribe audio file using a context manager to ensure file closure
        print("[DEBUG] Opening audio file for transcription...")
        with open(file_path, "rb") as audio_file:
            print("[DEBUG] Sending transcription request to Azure OpenAI...")
            transcription = client.audio.transcriptions.create(
                model=model_deployment, file=audio_file, response_format="text"
            )
        print("[DEBUG] Transcription received successfully.")

        # Display output
        print("\n--- Transcription Result ---")
        print(transcription)

    except Exception as ex:
        print(f"\n[ERROR] An error occurred during execution: {ex}")


if __name__ == "__main__":
    main()
