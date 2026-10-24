"""
Azure AI Foundry Agent Interaction Script.

This module initializes the AIProjectClient using DefaultAzureCredential,
connects to an Azure AI Foundry endpoint, and interacts with a deployed
agent by sending user prompts via the OpenAI client interface.
"""

from dotenv import load_dotenv
import os

# Import namespaces
from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient


def main():
    try:
        # Clear the console
        os.system("cls" if os.name == "nt" else "clear")

        # Get Configuration Settings
        load_dotenv()
        foundry_endpoint = os.getenv("FOUNDRY_ENDPOINT")
        agent_name = os.getenv("AGENT_NAME")

        # --- DEBUG: Validate environment variables ---
        print(f"[DEBUG] Target Agent Name: {agent_name}")
        if not foundry_endpoint or not agent_name:
            print(
                "[WARNING] Missing FOUNDRY_ENDPOINT or AGENT_NAME in environment variables."
            )
        print("-" * 50)

        # Get project client
        project_client = AIProjectClient(
            endpoint=foundry_endpoint,
            credential=DefaultAzureCredential(),
        )

        # Get an OpenAI client
        openai_client = project_client.get_openai_client()

        # Use the agent to get a response
        prompt = input("User prompt: ")

        # --- DEBUG: Log the outgoing request payload ---
        print(f"[DEBUG] Sending prompt to agent '{agent_name}'...")

        response = openai_client.responses.create(
            input=[{"role": "user", "content": prompt}],
            extra_body={
                "agent_reference": {"name": agent_name, "type": "agent_reference"}
            },
        )

        print(f"\n{agent_name}: {response.output_text}")
        print(f"\nResponse Details: {response.model_dump_json(indent=2)}")

    except Exception as ex:
        # --- DEBUG: Detailed exception output ---
        print(f"\n[ERROR] An error occurred during execution: {ex}")


if __name__ == "__main__":
    main()
