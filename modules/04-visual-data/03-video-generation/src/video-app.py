"""Azure AI Video Generation Client Application.

This module demonstrates text-to-video generation, video remixing, and
image-to-video generation using Sora models in Azure AI Foundry via the
OpenAI client and Azure Entra ID authentication (DefaultAzureCredential).
"""

import os
import time
import base64
from dotenv import load_dotenv

# Add references
from openai import OpenAI
from azure.identity import DefaultAzureCredential, get_bearer_token_provider

# Get configuration settings
load_dotenv()
endpoint = os.getenv("OPENAI_BASE_URL")
model_deployment = os.getenv("MODEL_DEPLOYMENT")

# Get the token provider for Azure OpenAI authentication
print("[DEBUG] Initializing DefaultAzureCredential and token provider...")
token_provider = get_bearer_token_provider(
    DefaultAzureCredential(), "https://cognitiveservices.azure.com/.default"
)
print("[DEBUG] Token provider created successfully.")

# Initialize the OpenAI client with the endpoint and token provider
print("[DEBUG] Initializing OpenAI client for video generation...")
client = OpenAI(
    base_url=endpoint,
    api_key=token_provider,
)
print("[DEBUG] OpenAI client initialized successfully.")


def main():
    """Runs the multi-step video generation, remixing, and image-to-video workflow.

    This function performs the following steps:
        1. Clears the console window.
        2. Step 1: Generates a video from a text prompt and polls for completion.
        3. Step 2: Remixes the generated video with a new style prompt.
        4. Step 3: Generates a new video using a reference image and a text prompt.

    Raises:
        Exception: Catches and displays any runtime errors encountered during execution.
    """
    # Clear the console
    os.system("cls" if os.name == "nt" else "clear")
    print("[DEBUG] Console cleared successfully.")

    try:
        print("=== Video Generation Application ===\n")
        print(f"[DEBUG] Using model deployment: {model_deployment}")

        # Step 1: Generate video from text prompt
        print("\nStep 1: Generating video from text prompt...")
        print("[DEBUG] Sending text-to-video generation request...")
        video = client.videos.create(
            model=model_deployment,
            prompt="A peaceful mountain lake at sunrise with mist rising from the water",
            size="1280x720",
            seconds="4",
        )
        print(f"[DEBUG] Video creation task submitted. ID: {video.id}")
        video = poll_video_status(video.id)

        if video.status == "completed":
            download_video(video.id, "original_video.mp4")
            original_video_id = video.id

            # Step 2: Remix the video with a different style
            print("\nStep 2: Remixing the video with a new color palette...")
            remixed = remix_video(
                original_video_id,
                "Shift the color palette to warm sunset tones with golden light",
            )

            if remixed.status == "completed":
                download_video(remixed.id, "remixed_video.mp4")

        # Step 3: Generate a video from a reference image
        print("\nStep 3: Generating a video from a reference image...")
        video = generate_video_from_image(
            image_path="reference.png",
            prompt="The scene comes to life with gentle movement and ambient lighting",
            size="1280x720",
            seconds="4",
        )
        if video.status == "completed":
            download_video(video.id, "image_based_video.mp4")

        print("\n=== Video generation complete ===")

    except Exception as ex:
        print(f"\n[ERROR] An error occurred during execution: {ex}")


def poll_video_status(video_id):
    """Polls the video generation status every 20 seconds until completion or failure.

    Args:
        video_id (str): The unique identifier of the video job.

    Returns:
        object: The final video object containing its status and metadata.
    """
    print(f"[DEBUG] Polling status for video ID: {video_id}...")
    video = client.videos.retrieve(video_id)

    while video.status not in ["completed", "failed", "cancelled"]:
        print(f"Status: {video.status}. Waiting 20 seconds...")
        print(f"[DEBUG] Current video status is '{video.status}'. Sleeping for 20s...")
        time.sleep(20)
        video = client.videos.retrieve(video_id)

    if video.status == "completed":
        print("[DEBUG] Video processing finished successfully.")
        print("Video successfully completed!")
    else:
        print(f"[ERROR] Video creation ended with status: {video.status}")

    return video


def remix_video(video_id, prompt):
    """Creates a remix of an existing video using a new style prompt.

    Args:
        video_id (str): The identifier of the source video.
        prompt (str): The new prompt describing the desired modification.

    Returns:
        object: The completed remixed video object.
    """
    print(f"Starting video remix for: {video_id}")
    print(f"[DEBUG] Submitting remix request with prompt: '{prompt}'...")

    video = client.videos.remix(
        video_id=video_id,
        prompt=prompt,
    )

    print(f"Remix started. New video ID: {video.id}")
    print(f"Initial status: {video.status}")

    # Poll for completion
    video = poll_video_status(video.id)
    return video


def download_video(video_id, output_filename="output.mp4"):
    """Downloads a completed video content to a local file path.

    Args:
        video_id (str): The unique identifier of the completed video.
        output_filename (str): The local destination filename.
    """
    print(f"Downloading video {video_id}...")
    print(f"[DEBUG] Requesting video binary stream for ID {video_id}...")

    content = client.videos.download_content(video_id, variant="video")
    print(f"[DEBUG] Writing video content to local file: {output_filename}")
    content.write_to_file(output_filename)
    print(f"Saved video to {output_filename}")


def generate_video_from_image(image_path, prompt, size="1280x720", seconds=8):
    """Generates a video using a reference image as the starting frame.

    Args:
        image_path (str): Path to the local reference image file.
        prompt (str): Text instructions guiding the motion/animation.
        size (str): Resolution of the output video.
        seconds (int): Duration of the video in seconds.

    Returns:
        object: The completed video object.
    """
    print(f"Starting video generation from image: {image_path}")
    print(f"[DEBUG] Opening reference image stream from {image_path}...")

    with open(image_path, "rb") as image_file:
        video = client.videos.create(
            model=model_deployment,
            prompt=prompt,
            size=size,
            seconds=seconds,
            input_reference=image_file,
        )

    print(f"Video creation started. ID: {video.id}")
    print(f"Initial status: {video.status}")

    # Poll for completion
    video = poll_video_status(video.id)
    return video


if __name__ == "__main__":
    main()
