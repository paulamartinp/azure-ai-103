"""Azure AI Foundry Agent Interactive Client Application.

This module provides an interactive command-line interface to interact with a
deployed AI agent in Microsoft Foundry using the Azure AI Projects client
and Azure Entra ID authentication (DefaultAzureCredential).
"""

from dotenv import load_dotenv
import os

# import namespaces
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient


def main():
    """Runs an interactive client loop for communicating with an Azure AI Foundry agent.

    This function performs the following steps:
        1. Clears the console window.
        2. Loads configuration settings from the .env file.
        3. Initializes the Azure AI Project Client with Entra ID credentials.
        4. Retrieves the OpenAI client from the project client.
        5. Runs an interactive prompt loop to send user queries to the specified agent and print responses.

    Raises:
        Exception: Catches and displays any runtime errors encountered during configuration, authentication, or agent execution.
    """
    try:
        # Clear the console
        os.system("cls" if os.name == "nt" else "clear")
        print("[DEBUG] Console cleared successfully.")

        # Get Configuration Settings
        load_dotenv()
        foundry_endpoint = os.getenv("FOUNDRY_ENDPOINT")
        agent_name = os.getenv("AGENT_NAME")
        print(
            f"[DEBUG] Loaded configuration. Endpoint: {foundry_endpoint} | Agent Name: {agent_name}"
        )

        # Get project client
        print("[DEBUG] Initializing AIProjectClient with DefaultAzureCredential...")
        project_client = AIProjectClient(
            endpoint=foundry_endpoint,
            credential=DefaultAzureCredential(),
        )
        print("[DEBUG] AIProjectClient initialized successfully.")

        # Get an OpenAI client
        print("[DEBUG] Retrieving OpenAI client from project client...")
        openai_client = project_client.get_openai_client()
        print("[DEBUG] OpenAI client retrieved successfully.")

        # Main loop
        print("\n--- Starting Interactive Agent Chat ---")
        while True:
            # Get user input
            prompt = input("\nUser prompt (or 'quit'): ")
            print(f"[DEBUG] Received user input prompt length: {len(prompt)}")

            if prompt.lower() == "quit" or len(prompt) == 0:
                print("[DEBUG] Exit condition met. Breaking out of chat loop.")
                break
            else:
                # Use the agent to get a response
                print(f"[DEBUG] Sending prompt to agent '{agent_name}'...")
                response = openai_client.responses.create(
                    input=[{"role": "user", "content": prompt}],
                    extra_body={
                        "agent_reference": {
                            "name": agent_name,
                            "type": "agent_reference",
                        }
                    },
                )
                print("[DEBUG] Response received from agent.")

                print(f"\n{agent_name}: {response.output_text}")

    except Exception as ex:
        print(f"\n[ERROR] An error occurred during execution: {ex}")


if __name__ == "__main__":
    main()
