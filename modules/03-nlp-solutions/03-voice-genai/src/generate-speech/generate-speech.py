import os
from pathlib import Path
from playsound3 import playsound
from dotenv import load_dotenv

# import namespaces
from openai import AzureOpenAI
from azure.identity import DefaultAzureCredential, get_bearer_token_provider


def main():
    """Connects to the Azure OpenAI text-to-speech service to synthesize voice audio, saves it as an MP3 file, and plays it locally.

    This function performs the following steps:
        1. Clears the console screen.
        2. Loads environment configuration settings for the model endpoint and deployment name.
        3. Authenticates and initializes the Azure OpenAI client using DefaultAzureCredential.
        4. Streams a generated text-to-speech response and saves it locally as 'speech.mp3'.
        5. Plays the audio file using the playsound library.

    Raises:
        Exception: Catches and prints any errors encountered during authentication, file writing, or audio playback.
    """
    try:
        # Clear the console for a clean output view
        os.system("cls" if os.name == "nt" else "clear")

        # Get Configuration Settings from environment variables
        load_dotenv()
        endpoint = os.getenv("MODEL_ENDPOINT")
        model_deployment = os.getenv("MODEL_NAME")
        speech_file_path = Path(__file__).parent / "speech.mp3"

        # Create the Azure OpenAI token provider and client using Azure AD credentials
        token_provider = get_bearer_token_provider(
            DefaultAzureCredential(), "https://ai.azure.com/.default"
        )

        client = AzureOpenAI(
            azure_endpoint=endpoint,
            azure_ad_token_provider=token_provider,
            api_version="2025-03-01-preview",
        )

        # Generate speech stream and save directly to file path
        with client.audio.speech.with_streaming_response.create(
            model=model_deployment,
            voice="alloy",
            input="My voice is my passport!",
            instructions="Speak in a serious tone.",
        ) as response:
            response.stream_to_file(speech_file_path)

        # Play the generated speech file locally
        playsound(speech_file_path)

    except Exception as ex:
        print(f"An error occurred during execution: {ex}")


if __name__ == "__main__":
    main()
