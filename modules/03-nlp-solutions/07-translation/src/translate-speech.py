"""Azure AI Speech Translation and Synthesis Interactive Client Application.

This module provides a command-line interface to capture speech input from a microphone,
translate it into multiple target languages (French, Spanish, Hindi) using the Azure Speech SDK
and Entra ID credentials, and synthesize the translations into audio output.
"""

import os
from dotenv import load_dotenv

# Import namespaces
from azure.identity import DefaultAzureCredential
import azure.cognitiveservices.speech as speech_sdk


def main():
    """Runs the speech translation and synthesis workflow.

    This function performs the following steps:
        1. Clears the console window.
        2. Loads configuration settings from the .env file.
        3. Initializes Entra ID credentials and the Azure Speech Translation configuration.
        4. Configures input speech recognition and target languages (French, Spanish, Hindi).
        5. Configures speech synthesis settings and voice mappings for audio output.
        6. Captures and translates speech from the default microphone.
        7. Iterates through translation results, prints text, and synthesizes speech output.

    Raises:
        Exception: Catches and displays any runtime errors encountered during configuration, authentication, or speech execution.
    """
    try:
        # Clear the console
        os.system("cls" if os.name == "nt" else "clear")
        print("[DEBUG] Console cleared successfully.")

        # Get Configuration Settings
        load_dotenv()
        foundry_endpoint = os.getenv("FOUNDRY_ENDPOINT")
        print(f"[DEBUG] Loaded configuration. Endpoint: {foundry_endpoint}")

        # Configure translation authentication and client settings
        print("[DEBUG] Initializing DefaultAzureCredential...")
        credential = DefaultAzureCredential()
        print("[DEBUG] DefaultAzureCredential initialized successfully.")

        print("[DEBUG] Configuring SpeechTranslationConfig...")
        translation_cfg = speech_sdk.translation.SpeechTranslationConfig(
            token_credential=credential, endpoint=foundry_endpoint
        )
        translation_cfg.speech_recognition_language = "en-US"
        translation_cfg.add_target_language("fr")
        translation_cfg.add_target_language("es")
        translation_cfg.add_target_language("hi")
        print(
            "[DEBUG] Speech translation configuration completed with target languages: fr, es, hi."
        )

        # Set up audio input from default microphone and translation recognizer
        print("[DEBUG] Setting up microphone audio input configuration...")
        audio_in_cfg = speech_sdk.AudioConfig(use_default_microphone=True)

        print("[DEBUG] Initializing TranslationRecognizer...")
        translator = speech_sdk.translation.TranslationRecognizer(
            translation_config=translation_cfg, audio_config=audio_in_cfg
        )
        print("Ready to translate from", translation_cfg.speech_recognition_language)

        # Configure speech for synthesis of translations
        print("[DEBUG] Configuring SpeechConfig for text-to-speech synthesis...")
        speech_cfg = speech_sdk.SpeechConfig(
            token_credential=credential, endpoint=foundry_endpoint
        )
        voices = {
            "fr": "fr-FR-HenriNeural",
            "es": "es-ES-ElviraNeural",
            "hi": "hi-IN-MadhurNeural",
        }
        print("Ready to use speech service.")

        # Translate user speech
        print("Speak now...")
        print("[DEBUG] Waiting for speech recognition input (recognize_once_async)...")
        translation_results = translator.recognize_once_async().get()
        print(f"[DEBUG] Speech recognized text: '{translation_results.text}'")
        print(f"Translating '{translation_results.text}'")

        # Print and speak the translation results
        translations = translation_results.translations
        print(
            f"[DEBUG] Processing translations for {len(translations)} target languages..."
        )

        for translation_language in translations:
            translated_text = translations[translation_language]
            print(
                f"[DEBUG] Target language '{translation_language}': '{translated_text}'"
            )
            print(f"{translation_language}: '{translated_text}'")

            print(
                f"[DEBUG] Configuring voice for synthesis: {voices.get(translation_language)}"
            )
            speech_cfg.speech_synthesis_voice_name = voices.get(translation_language)

            print("[DEBUG] Setting up audio output config for default speaker...")
            audio_out_cfg = speech_sdk.audio.AudioOutputConfig(use_default_speaker=True)

            print("[DEBUG] Initializing SpeechSynthesizer...")
            speech_synthesizer = speech_sdk.SpeechSynthesizer(speech_cfg, audio_out_cfg)

            print(
                f"[DEBUG] Synthesizing speech for language '{translation_language}'..."
            )
            speak = speech_synthesizer.speak_text_async(translated_text).get()

            if speak.reason != speech_sdk.ResultReason.SynthesizingAudioCompleted:
                print(
                    f"[ERROR] Audio synthesis failed for {translation_language}. Reason: {speak.reason}"
                )
            else:
                print(
                    f"[DEBUG] Audio synthesis completed successfully for {translation_language}."
                )

    except Exception as ex:
        print(f"\n[ERROR] An error occurred during execution: {ex}")


if __name__ == "__main__":
    main()
