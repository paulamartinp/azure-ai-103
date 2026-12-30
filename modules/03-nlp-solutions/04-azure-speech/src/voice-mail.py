"""Azure AI Speech Interactive CLI Application.

This module provides an interactive command-line interface to perform
speech synthesis (converting text greetings to audio files) and speech
recognition (transcribing local .wav audio files) using Azure AI Speech
Services backed by Azure Entra ID authentication (DefaultAzureCredential).
"""

from dotenv import load_dotenv
import os
from playsound3 import playsound

# import namespaces
from azure.identity import DefaultAzureCredential
import azure.cognitiveservices.speech as speech_sdk


def main():
    """Runs an interactive CLI application for Azure AI Speech operations.

    This function performs the following steps:
        1. Clears the console window.
        2. Loads configuration settings from the .env file.
        3. Initializes Azure Entra ID authentication (`DefaultAzureCredential`) and configures the Azure Speech SDK client.
        4. Presents an interactive menu allowing the user to record/synthesize a greeting, transcribe audio messages, or exit.

    Raises:
        Exception: Catches and displays any runtime errors encountered during configuration, authentication, synthesis, or recognition.
    """
    try:
        # Clear the console
        os.system("cls" if os.name == "nt" else "clear")
        print("[DEBUG] Console cleared successfully.")

        # Get Configuration Settings
        load_dotenv()
        foundry_endpoint = os.getenv("FOUNDRY_ENDPOINT")
        foundry_key = os.getenv("FOUNDRY_KEY")
        print(f"[DEBUG] Configuration loaded. Endpoint: {foundry_endpoint}")

        # Create speech_config using Entra ID authentication
        print(
            "[DEBUG] Initializing Azure Entra ID credential and Speech SDK configuration..."
        )
        credential = DefaultAzureCredential()
        speech_config = speech_sdk.SpeechConfig(
            token_credential=credential, endpoint=foundry_endpoint
        )
        print("[DEBUG] Speech configuration established.")

        # Loop until user quits
        inputText = ""
        while inputText.lower() != "3":
            inputText = input(
                "Choose an option:\n1: Record a greeting\n2: Transcribe messages\n3: Exit\n"
            )
            print(f"[DEBUG] User selected option: {inputText}")

            if inputText != "3":
                if inputText == "1":
                    record_greeting(speech_config)
                elif inputText == "2":
                    transcribe_messages(speech_config)
                elif inputText == "3":
                    print("Exiting...")
                    return
                else:
                    print("Invalid option, please try again.")

    except Exception as ex:
        print(f"\n[ERROR] An error occurred during execution: {ex}")


def record_greeting(speech_config):
    """Prompts the user for text input and synthesizes it into an audio file (.wav) using Azure Speech Services.

    Args:
        speech_config (speech_sdk.SpeechConfig): The active Azure Speech configuration instance.
    """
    print("\n[DEBUG] Entering record_greeting function...")
    print("Recording greeting...")

    # Get greeting message from user
    greeting_message = input("Enter your greeting message: ")
    print(f"[DEBUG] Greeting text received: '{greeting_message}'")

    # Synthesize the greeting message to an audio file
    output_file = "greeting.wav"
    audio_config = speech_sdk.audio.AudioOutputConfig(filename=output_file)

    speech_config.speech_synthesis_voice_name = "en-US-Serena:DragonHDLatestNeural"

    speech_synthesizer = speech_sdk.SpeechSynthesizer(
        speech_config=speech_config, audio_config=audio_config
    )

    print("[DEBUG] Starting speech synthesis...")
    result = speech_synthesizer.speak_text_async(greeting_message).get()

    if result.reason == speech_sdk.ResultReason.SynthesizingAudioCompleted:
        print(f"Greeting recorded and saved to {output_file}")
        speech_synthesizer = None  # Release the synthesizer resources
        print("[DEBUG] Synthesizer resources released successfully.")
    else:
        print(f"[ERROR] Error recording greeting: {result.reason}")


def transcribe_messages(speech_config):
    """Iterates through a local directory of audio files, plays them, and transcribes them using Azure Speech Recognition.

    Args:
        speech_config (speech_sdk.SpeechConfig): The active Azure Speech configuration instance.
    """
    print("\n[DEBUG] Entering transcribe_messages function...")
    print("Transcribing messages...")

    messages_folder = "messages"
    if not os.path.exists(messages_folder):
        print(f"[WARNING] The directory '{messages_folder}' does not exist.")
        return

    for file_name in os.listdir(messages_folder):
        if file_name.endswith(".wav"):
            print(f"\n[DEBUG] Processing file: {file_name}")
            print(f"Transcribing {file_name}...")
            file_path = os.path.join(messages_folder, file_name)

            # Play the audio file locally
            print(f"[DEBUG] Playing audio file: {file_path}")
            playsound(file_path)

            # Transcribe the audio file
            audio_config = speech_sdk.audio.AudioConfig(filename=file_path)
            speech_recognizer = speech_sdk.SpeechRecognizer(
                speech_config=speech_config, audio_config=audio_config
            )

            print("[DEBUG] Sending recognition request to Azure Speech SDK...")
            result = speech_recognizer.recognize_once_async().get()

            if result.reason == speech_sdk.ResultReason.RecognizedSpeech:
                print(f"Transcription: {result.text}")
            else:
                print(f"[ERROR] Error transcribing message: {result.reason}")


if __name__ == "__main__":
    main()
