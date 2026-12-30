"""Azure AI Vision-enabled Generative AI Interactive Client Application.

This module provides an interactive command-line interface to interact with a
vision-enabled AI model in Azure AI Foundry using the OpenAI client
and Azure Entra ID authentication (DefaultAzureCredential), supporting both
web image URLs and local base64-encoded images.
"""

import os
import base64
from pathlib import Path
from dotenv import load_dotenv

# Add references
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from openai import OpenAI


def main():
    """Runs an interactive vision-enabled chat loop supporting web and local images.

    This function performs the following steps:
        1. Clears the console window.
        2. Loads configuration settings from the .env file.
        3. Initializes the Azure Entra ID token provider and OpenAI client.
        4. Runs an interactive prompt loop to send user questions and either a web or local image to the model.

    Raises:
        Exception: Catches and displays any runtime errors encountered during execution.
    """
    # Clear the console
    os.system("cls" if os.name == "nt" else "clear")
    print("[DEBUG] Console cleared successfully.")

    try:
        # Get configuration settings
        load_dotenv()
        openai_endpoint = os.getenv("ENDPOINT")
        model_deployment = os.getenv("MODEL_DEPLOYMENT")
        print(
            f"[DEBUG] Loaded configuration. Endpoint: {openai_endpoint} | Model Deployment: {model_deployment}"
        )

        # Create an OpenAI client with Azure Entra ID token provider
        print("[DEBUG] Initializing DefaultAzureCredential and token provider...")
        credential = DefaultAzureCredential()
        token_provider = get_bearer_token_provider(
            credential, "https://ai.azure.com/.default"
        )
        print("[DEBUG] Token provider created successfully.")

        print("[DEBUG] Initializing OpenAI client...")
        client = OpenAI(base_url=openai_endpoint, api_key=token_provider())
        print("[DEBUG] OpenAI client initialized successfully.")

        # Initialize system prompt
        system_message = "You are an AI assistant in a grocery store that sells fruit. You provide detailed answers to questions about produce."
        print("[DEBUG] System message initialized.")

        # Loop until the user types 'quit'
        print("[DEBUG] Entering interactive vision chat loop...")
        while True:
            prompt = input(
                "\nAsk a question about the image\n(or type 'quit' to exit)\n"
            )
            print(f"[DEBUG] Received user prompt length: {len(prompt)}")

            if prompt.lower() == "quit":
                print("[DEBUG] Exit condition met. Breaking out of chat loop.")
                break
            elif len(prompt) == 0:
                print("[DEBUG] Empty prompt entered.")
                print("Please enter a question.\n")
                continue

            # Choose image source (Web URL vs Local File)
            source_choice = input(
                "Choose image source - [1] Web URL (Orange), [2] Local File (mystery-fruit.jpeg): "
            ).strip()

            image_content_url = ""
            if source_choice == "2":
                # Handle local image via base64 data URL
                image_path = Path("mystery-fruit.jpeg")
                print(f"[DEBUG] Loading local image from path: {image_path}")

                if not image_path.exists():
                    print(f"[ERROR] Local image file not found: {image_path}")
                    continue

                with open(image_path, "rb") as image_file:
                    image_data = base64.b64encode(image_file.read()).decode("utf-8")
                image_content_url = f"data:image/jpeg;base64,{image_data}"
                print("[DEBUG] Local image encoded to base64 successfully.")
            else:
                # Default to web image URL
                image_content_url = "https://microsoftlearning.github.io/mslearn-ai-vision/Labfiles/gen-ai-vision/orange.jpeg"
                print(f"[DEBUG] Using web image URL: {image_content_url}")

            print("Getting a response ...\n")
            print(
                f"[DEBUG] Sending multimodal request to model '{model_deployment}'..."
            )

            response = client.responses.create(
                model=model_deployment,
                input=[
                    {"role": "developer", "content": system_message},
                    {
                        "role": "user",
                        "content": [
                            {"type": "input_text", "text": prompt},
                            {"type": "input_image", "image_url": image_content_url},
                        ],
                    },
                ],
            )
            print("[DEBUG] Response received successfully from vision model.")
            print("\n--- Answer ---")
            print(response.output_text)
            print("-" * 14)

    except Exception as ex:
        print(f"\n[ERROR] An error occurred during execution: {ex}")


if __name__ == "__main__":
    main()
