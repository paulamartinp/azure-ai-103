"""Azure AI Image Generation Interactive Client Application.

This module provides an interactive command-line interface to generate images
from natural language prompts using an image generation model in Azure AI Foundry
via the OpenAI client and Azure Entra ID authentication (DefaultAzureCredential).
"""

import os
import json
import base64
from pathlib import Path
from dotenv import load_dotenv

# Add references
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from openai import OpenAI


def main():
    """Runs an interactive image generation loop using Azure OpenAI.

    This function performs the following steps:
        1. Clears the console window.
        2. Loads configuration settings from the .env file.
        3. Initializes the Azure Entra ID token provider and OpenAI client.
        4. Prompts the user for a text description to generate an image.
        5. Calls the image generation model, decodes the base64 output, and saves the file locally.

    Raises:
        Exception: Catches and displays any runtime errors encountered during execution.
    """
    # Clear the console
    os.system("cls" if os.name == "nt" else "clear")
    print("[DEBUG] Console cleared successfully.")

    try:
        # Get configuration settings
        load_dotenv()
        endpoint = os.getenv("ENDPOINT")
        model_deployment = os.getenv("MODEL_DEPLOYMENT")
        print(
            f"[DEBUG] Loaded configuration. Endpoint: {endpoint} | Model Deployment: {model_deployment}"
        )

        # Initialize the client with Entra ID token provider
        print("[DEBUG] Initializing DefaultAzureCredential and token provider...")
        token_provider = get_bearer_token_provider(
            DefaultAzureCredential(
                exclude_environment_credential=True,
                exclude_managed_identity_credential=True,
            ),
            "https://cognitiveservices.azure.com/.default",
        )
        print("[DEBUG] Token provider created successfully.")

        print("[DEBUG] Initializing OpenAI client...")
        client = OpenAI(
            base_url=endpoint,
            api_key=token_provider(),
        )
        print("[DEBUG] OpenAI client initialized successfully.")

        img_no = 0
        # Loop until the user types 'quit'
        print("[DEBUG] Entering interactive image generation loop...")
        while True:
            # Get input text
            input_text = input("Enter the prompt (or type 'quit' to exit): ")
            print(f"[DEBUG] Received user prompt length: {len(input_text)}")

            if input_text.lower() == "quit":
                print("[DEBUG] Exit condition met. Breaking out of generation loop.")
                break
            if len(input_text) == 0:
                print("[DEBUG] Empty prompt entered.")
                print("Please enter a prompt.")
                continue

            # Generate an image
            print(
                f"[DEBUG] Sending image generation request to deployment '{model_deployment}'..."
            )
            img = client.images.generate(model=model_deployment, prompt=input_text, n=1)
            print("[DEBUG] Image generation response received successfully.")

            print("[DEBUG] Parsing response JSON and decoding base64 image data...")
            json_response = json.loads(img.model_dump_json())
            image_data = json_response["data"][0].get("b64_json")
            image_data_in_bytes = base64.b64decode(image_data)
            print("[DEBUG] Image data decoded successfully.")

            # Save the image
            img_no += 1
            file_name = f"image_{img_no}.png"
            print(f"[DEBUG] Saving image as {file_name}...")
            save_image(image_data_in_bytes, file_name)

    except Exception as ex:
        print(f"\n[ERROR] An error occurred during execution: {ex}")


def save_image(image_data, file_name):
    """Saves binary image data to a local 'images' directory.

    Args:
        image_data (bytes): The raw binary content of the image.
        file_name (str): The filename for the saved image.
    """
    # Set the directory for the stored image
    image_dir = os.path.join(os.getcwd(), "images")

    # If the directory doesn't exist, create it
    if not os.path.isdir(image_dir):
        print(f"[DEBUG] Creating local directory for images: {image_dir}")
        os.mkdir(image_dir)

    # Initialize the image path (note the filetype should be png)
    image_path = os.path.join(image_dir, file_name)

    # Save the generated image
    print(f"[DEBUG] Writing binary data to file path: {image_path}")
    with open(image_path, "wb") as image_file:
        image_file.write(image_data)
    print(f"Image saved as {image_path}")


if __name__ == "__main__":
    main()
